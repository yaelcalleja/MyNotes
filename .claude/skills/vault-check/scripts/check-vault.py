#!/usr/bin/env python3
"""Validación estructural del vault Dev-Sec-Ops.

Comprueba:
  - enlaces rotos: [[wikilinks]], ![[embeds]] y [texto](ruta) internos   (error)
  - dominios sin índice `00 - MOC <Dominio>.md`                         (error)
  - notas no alcanzables desde el MOC de su dominio                     (aviso)
  - nombres fuera de convención (numeración / emoji de carpeta)         (aviso)
  - tags de frontmatter que no son minúsculas kebab-case                (aviso)

Solo lectura. Imprime un informe; código de salida 1 si hay errores.

Uso: check-vault.py [--root RUTA] [--max N] [--solo CATEGORIA ...] [--json]
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

# Carpetas que no se recorren
SKIP_DIRS = {".git", ".obsidian", ".smart-env", ".trash", ".claude"}
# Carpetas cuyo contenido no se lee (privadas): sus nombres sí cuentan como destinos de enlace
PRIVATE_DIRS = {"Universidad de Guadalajara"}
# Carpetas con marcadores a propósito o del harness: no se validan sus enlaces
NO_SCAN_DIRS = {"templates", "sondeo", "labs"}
# Subcarpetas exentas de la regla "emoji de carpeta": cada nota usa su propio emoji
EMOJI_EXEMPT = {"🏗️ Solution Architectures (Esquema)"}
# Carpetas de primer nivel que no son dominios de conocimiento
HARNESS_DIRS = {"docs", "templates", "sondeo", "labs"} | PRIVATE_DIRS

WIKILINK = re.compile(r"(!?)\[\[([^\]]*?)\]\]")
MDLINK = re.compile(r"(!?)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")
SEQ_NAME = re.compile(r"^\d{2}(\.\d+)? - ")
KEBAB = re.compile(r"^[a-z0-9áéíóúñü]+(-[a-z0-9áéíóúñü]+)*(/[a-z0-9áéíóúñü]+(-[a-z0-9áéíóúñü]+)*)*$")


def norm(s):
    """Normaliza para comparar nombres: NFC, sin selectores de variante, minúsculas."""
    return unicodedata.normalize("NFC", s).replace("️", "").casefold()


def first_token(name):
    return name.split(" ", 1)[0]


def is_emoji_token(tok):
    return bool(tok) and any(unicodedata.category(c) == "So" for c in tok)


class Vault:
    def __init__(self, root):
        self.root = root
        self.files = []  # todas las rutas relativas (Path)
        for p in root.rglob("*"):
            rel = p.relative_to(root)
            if any(part in SKIP_DIRS for part in rel.parts) or not p.is_file():
                continue
            self.files.append(rel)
        self.by_name = defaultdict(list)  # nombre normalizado (sin .md) -> rutas
        self.by_path = {}  # ruta normalizada (sin .md) -> ruta
        for rel in self.files:
            key = str(rel)[:-3] if rel.suffix == ".md" else str(rel)
            name = rel.stem if rel.suffix == ".md" else rel.name
            self.by_name[norm(name)].append(rel)
            self.by_path[norm(key)] = rel
        self.notes = [
            f for f in self.files
            if f.suffix == ".md" and f.parts[0] not in PRIVATE_DIRS | NO_SCAN_DIRS
        ]

    def resolve(self, target, source):
        """Resuelve un destino de wikilink como Obsidian: ruta, sufijo de ruta o nombre."""
        t = norm(target.strip().lstrip("/"))
        if t in self.by_path or (t.endswith(".md") and t[:-3] in self.by_path):
            return self.by_path.get(t) or self.by_path[t[:-3]]
        if t.endswith(".md") and t[:-3] in self.by_name:
            t = t[:-3]
        cand = self.by_name.get(t.rsplit("/", 1)[-1], [])
        if "/" in t:
            cand = [c for c in cand if norm(str(c)).removesuffix(".md").endswith(t)]
        if not cand:
            return None
        # Ante nombres duplicados, Obsidian prefiere el más cercano a la nota origen
        cand.sort(key=lambda c: (c.parent != source.parent, len(c.parts)))
        return cand[0]

    def resolve_md(self, target, source):
        t = unquote(target.split("#", 1)[0])
        if not t or re.match(r"^[a-z][a-z0-9+.-]*:", t, re.I):
            return "external"
        for base in (source.parent, Path()):
            p = (self.root / base / t).resolve()
            try:
                rel = p.relative_to(self.root.resolve())
            except ValueError:
                continue
            if rel in set(self.files) or (self.root / rel).exists():
                return rel
        return self.resolve(t, source)


def read_body(path):
    """Devuelve (frontmatter_lines, body_lines_without_code)."""
    text = path.read_text(encoding="utf-8", errors="replace").splitlines()
    fm, start = [], 0
    if text and text[0].strip() == "---":
        for i in range(1, len(text)):
            if text[i].strip() == "---":
                fm, start = text[1:i], i + 1
                break
    body, in_code = [], False
    for n, line in enumerate(text[start:], start + 1):
        if FENCE.match(line):
            in_code = not in_code
            continue
        if not in_code:
            body.append((n, INLINE_CODE.sub("", line)))
    return fm, body


def parse_tags(fm):
    tags, in_tags = [], False
    for line in fm:
        if re.match(r"^tags\s*:", line):
            rest = line.split(":", 1)[1].strip()
            if rest:
                tags += [t.strip(" '\"#") for t in rest.strip("[]").split(",") if t.strip()]
                in_tags = False
            else:
                in_tags = True
        elif in_tags and re.match(r"^\s*-\s+", line):
            tags.append(line.split("-", 1)[1].strip(" '\"#"))
        elif in_tags and line.strip():
            in_tags = False
    return tags


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=Path(__file__).resolve().parents[4], type=Path)
    ap.add_argument("--max", type=int, default=15, help="máx. elementos por categoría (0 = todos)")
    ap.add_argument("--solo", nargs="+", metavar="CAT",
                    help="enlaces | moc | huerfanas | nombres | tags")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    root = args.root.resolve()
    v = Vault(root)
    issues = defaultdict(list)  # categoría -> [(nivel, mensaje)]
    links = defaultdict(set)  # nota -> notas enlazadas

    for note in v.notes:
        fm, body = read_body(root / note)
        if not note.name.endswith(".excalidraw.md"):
            for tag in parse_tags(fm):
                if tag and not KEBAB.match(tag):
                    issues["tags"].append(("aviso", f"{note}: tag '{tag}'"))
        for n, line in body:
            for bang, raw in WIKILINK.findall(line):
                target = raw.split("|", 1)[0].split("#", 1)[0]
                if not target.strip():
                    if raw.startswith("#") or "#" in raw.split("|", 1)[0]:
                        continue  # enlace a encabezado/bloque de la misma nota
                    issues["enlaces"].append(("error", f"{note}:{n}: enlace vacío [[{raw}]]"))
                    continue
                dest = v.resolve(target, note)
                if dest is None:
                    kind = "embed" if bang else "enlace"
                    issues["enlaces"].append(("error", f"{note}:{n}: {kind} roto [[{target}]]"))
                elif dest.suffix == ".md":
                    links[note].add(dest)
            for bang, raw in MDLINK.findall(line):
                dest = v.resolve_md(raw, note)
                if dest is None:
                    issues["enlaces"].append(("error", f"{note}:{n}: enlace roto ({raw})"))
                elif dest != "external" and dest.suffix == ".md":
                    links[note].add(dest)

    # Dominios: carpetas de primer nivel con notas, salvo harness/privadas
    domains = defaultdict(list)
    for note in v.notes:
        if len(note.parts) > 1 and note.parts[0] not in HARNESS_DIRS:
            domains[note.parts[0]].append(note)

    for dom, notes in sorted(domains.items()):
        mocs = [n for n in notes if len(n.parts) == 2 and n.name.startswith("00 - MOC ")]
        if not mocs:
            issues["moc"].append(("error", f"{dom}/: sin '00 - MOC <Dominio>.md'"))
        else:
            seen, stack = set(mocs), list(mocs)
            while stack:
                for nxt in links[stack.pop()]:
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            for n in sorted(set(notes) - seen):
                if not n.name.endswith(".excalidraw.md"):
                    issues["huerfanas"].append(("aviso", f"{n}: no alcanzable desde {mocs[0].name}"))

        top = [n for n in notes if len(n.parts) == 2 and n not in mocs]
        sequential = top and sum(bool(SEQ_NAME.match(n.name)) for n in top) > len(top) / 2
        for n in notes:
            if n in mocs or n.name.endswith(".excalidraw.md"):
                continue
            if sequential and len(n.parts) == 2 and not SEQ_NAME.match(n.name):
                issues["nombres"].append(("aviso", f"{n}: falta prefijo 'NN - ' (curso secuencial)"))
            if len(n.parts) >= 3:
                folder_tok = first_token(n.parts[-2])
                if n.parts[-2] not in EMOJI_EXEMPT and is_emoji_token(folder_tok) and norm(first_token(n.name)) != norm(folder_tok):
                    issues["nombres"].append(("aviso", f"{n}: no empieza con el emoji de su carpeta ({folder_tok})"))

    cats = args.solo or ["enlaces", "moc", "huerfanas", "nombres", "tags"]
    report = {c: issues.get(c, []) for c in cats}
    errors = sum(1 for c in cats for lvl, _ in report[c] if lvl == "error")

    if args.json:
        print(json.dumps({c: [m for _, m in report[c]] for c in cats}, ensure_ascii=False, indent=2))
    else:
        print(f"Vault: {root.name} — {len(v.notes)} notas, {len(domains)} dominios\n")
        for c in cats:
            items = report[c]
            print(f"[{c}] {len(items)}")
            shown = items if args.max == 0 else items[: args.max]
            for lvl, msg in shown:
                print(f"  {'✗' if lvl == 'error' else '!'} {msg}")
            if len(items) > len(shown):
                print(f"  … {len(items) - len(shown)} más (usa --max 0 o --solo {c})")
        print(f"\nResultado: {errors} errores, {sum(len(r) for r in report.values()) - errors} avisos")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
