#!/usr/bin/env python3
"""Normaliza el frontmatter de una nota al formato base del vault.

Formato base (orden fijo):
  tags:     lista; 1.º el tag de dominio, luego los de tema (minúsculas kebab-case); los MOC llevan `moc`
  aliases:  lista (puede ir vacía)
  tipo:     moc | leccion | referencia | nota
  estado:   borrador | en-revision | completa
  creada:   AAAA-MM-DD (fecha del primer commit de la nota en Git)
Las demás propiedades (p. ej. notion-id) se conservan tal cual, al final.
El cuerpo de la nota no se modifica nunca.

Uso:
  frontmatter.py --resumen [DOMINIO]          estado del frontmatter por nota (no escribe)
  frontmatter.py NOTA [--tags a,b] [--tipo T] [--estado E] [--alias "x"]
                                              muestra el diff propuesto (no escribe)
  frontmatter.py NOTA ... --apply             escribe el cambio
"""
import argparse
import difflib
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PRIVATE = "Universidad de Guadalajara"
SKIP_DIRS = {".git", ".obsidian", ".smart-env", ".trash", ".claude", "templates", "task", "docs", PRIVATE}
# Carpeta de primer nivel -> tag de dominio
DOMAIN_TAGS = {
    "AWS Certified Solutions Architect Associate": "aws",
    "CI-CD": "ci-cd",
    "Linux": "linux",
}
KNOWN = ["tags", "aliases", "tipo", "estado", "creada"]
TIPOS = {"moc", "leccion", "referencia", "nota"}
ESTADOS = {"borrador", "en-revision", "completa"}
SEQ_NAME = re.compile(r"^\d{2}(\.\d+)? - ")
KEY_LINE = re.compile(r"^([A-Za-z0-9_-]+)\s*:(.*)$")


def slug(tag):
    t = unicodedata.normalize("NFC", tag).strip().strip("'\"").lstrip("#").lower()
    return re.sub(r"[\s_]+", "-", t)


def split_note(text):
    """Devuelve (bloques_frontmatter | None, cuerpo). Cada bloque = (clave, [líneas])."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            blocks, cur = [], None
            for line in lines[1:i]:
                m = KEY_LINE.match(line)
                if m and not line.startswith((" ", "\t")):
                    cur = (m.group(1), [line])
                    blocks.append(cur)
                elif cur:
                    cur[1].append(line)
            return blocks, "\n".join(lines[i + 1:])
    return None, text  # frontmatter sin cerrar: se trata como cuerpo


def parse_list(block_lines):
    head = block_lines[0].split(":", 1)[1].strip()
    if head.startswith("["):
        return [x for x in (i.strip() for i in head.strip("[]").split(",")) if x]
    if head:
        return [head]
    return [l.split("-", 1)[1].strip() for l in block_lines[1:] if re.match(r"^\s*-\s+", l)]


def parse_scalar(block_lines):
    return block_lines[0].split(":", 1)[1].strip().strip("'\"")


def git_created(path):
    try:
        out = subprocess.run(
            ["git", "-C", str(ROOT), "log", "--follow", "--diff-filter=A", "--format=%as", "--", str(path)],
            capture_output=True, text=True, check=True).stdout.split()
        if out:
            return out[-1]
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    return date.fromtimestamp((ROOT / path).stat().st_mtime).isoformat()


def default_tipo(rel):
    if rel.name.startswith("00 - MOC "):
        return "moc"
    if len(rel.parts) == 1:
        return "referencia"
    if SEQ_NAME.match(rel.name):
        return "leccion"
    return "nota"


def yaml_list(key, items):
    if not items:
        return [f"{key}: []"]
    return [f"{key}:"] + [f"  - {i}" for i in items]


def build(rel, text, extra_tags=(), tipo=None, estado=None, aliases=()):
    blocks, body = split_note(text)
    blocks = blocks or []
    get = {k: v for k, v in blocks}
    if "excalidraw-plugin" in get:
        raise SystemExit(f"{rel}: es un dibujo de Excalidraw; su frontmatter lo gestiona el plugin. Se omite.")

    domain = DOMAIN_TAGS.get(rel.parts[0]) if len(rel.parts) > 1 else None
    tags = [slug(t) for t in (parse_list(get["tags"]) if "tags" in get else [])]
    tags += [slug(t) for t in extra_tags]
    tipo = tipo or (parse_scalar(get["tipo"]) if "tipo" in get else default_tipo(rel))
    if tipo == "moc":
        tags.append("moc")
    ordered = ([domain] if domain else []) + [t for t in tags if t and t != domain]
    tags = list(dict.fromkeys(ordered))
    if not tags:
        raise SystemExit(f"{rel}: la nota no tiene dominio; indica al menos un tag con --tags.")

    al = parse_list(get["aliases"]) if "aliases" in get else []
    al = list(dict.fromkeys(al + list(aliases)))
    estado = estado or (parse_scalar(get["estado"]) if "estado" in get else
                        "borrador" if not body.strip() else "en-revision")
    creada = parse_scalar(get["creada"]) if "creada" in get else git_created(rel)

    if tipo not in TIPOS:
        raise SystemExit(f"tipo '{tipo}' no válido: {', '.join(sorted(TIPOS))}")
    if estado not in ESTADOS:
        raise SystemExit(f"estado '{estado}' no válido: {', '.join(sorted(ESTADOS))}")

    fm = yaml_list("tags", tags) + yaml_list("aliases", al) + [
        f"tipo: {tipo}", f"estado: {estado}", f"creada: {creada}"]
    for k, lines in blocks:  # propiedades desconocidas, literales y en su orden
        if k not in KNOWN:
            fm += lines
    return "---\n" + "\n".join(fm) + "\n---\n" + body


def issues(rel, text):
    blocks, _ = split_note(text)
    if blocks is None:
        return ["sin frontmatter"]
    keys = {k: v for k, v in blocks}
    if "excalidraw-plugin" in keys:
        return None
    out = [f"falta {k}" for k in KNOWN if k not in keys]
    domain = DOMAIN_TAGS.get(rel.parts[0]) if len(rel.parts) > 1 else None
    tags = [slug(t) for t in parse_list(keys["tags"])] if "tags" in keys else []
    if domain and tags and tags[0] != domain:
        out.append(f"1.er tag no es '{domain}'")
    if "tipo" in keys and parse_scalar(keys["tipo"]) not in TIPOS:
        out.append("tipo no válido")
    if "estado" in keys and parse_scalar(keys["estado"]) not in ESTADOS:
        out.append("estado no válido")
    if [k for k, _ in blocks if k in KNOWN] != [k for k in KNOWN if k in keys]:
        out.append("orden de propiedades")
    return out


def resolve(note):
    p = Path(note)
    p = (p if p.is_absolute() else Path.cwd() / p).resolve()
    try:
        rel = p.relative_to(ROOT)
    except ValueError:
        raise SystemExit(f"{note}: fuera del vault")
    if rel.parts[0] == PRIVATE:
        raise SystemExit(f"{note}: carpeta privada, no se procesa")
    if p.suffix != ".md" or not p.is_file():
        raise SystemExit(f"{note}: no es una nota .md existente")
    return rel


def resumen(domain):
    notes = sorted(
        p.relative_to(ROOT) for p in ROOT.rglob("*.md")
        if not set(p.relative_to(ROOT).parts) & SKIP_DIRS
        and (domain is None or p.relative_to(ROOT).parts[0] == domain))
    ok = 0
    for rel in notes:
        found = issues(rel, (ROOT / rel).read_text(encoding="utf-8"))
        if found is None:
            print(f"  · {rel}  (Excalidraw, se omite)")
        elif found:
            print(f"  ✗ {rel}: {', '.join(found)}")
        else:
            ok += 1
    total = sum(1 for r in notes if issues(r, (ROOT / r).read_text(encoding="utf-8")) is not None)
    print(f"\n{ok}/{total} notas cumplen el formato base")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("nota", nargs="?")
    ap.add_argument("--resumen", nargs="?", const="", metavar="DOMINIO",
                    help="carpeta de primer nivel (p. ej. CI-CD); vacío = todo el vault")
    ap.add_argument("--tags", default="", help="tags de tema a añadir, separados por comas")
    ap.add_argument("--tipo", choices=sorted(TIPOS))
    ap.add_argument("--estado", choices=sorted(ESTADOS))
    ap.add_argument("--alias", action="append", default=[])
    ap.add_argument("--apply", action="store_true", help="escribir el cambio (sin esto solo muestra el diff)")
    args = ap.parse_args()

    if args.resumen is not None:
        resumen(args.resumen or None)
        return 0
    if not args.nota:
        ap.error("indica una nota o --resumen")

    rel = resolve(args.nota)
    old = (ROOT / rel).read_text(encoding="utf-8")
    new = build(rel, old, [t for t in args.tags.split(",") if t.strip()], args.tipo, args.estado, args.alias)
    if new == old:
        print(f"{rel}: ya cumple el formato base, sin cambios")
        return 0
    # El cuerpo no cambia: el diff solo muestra el encabezado y 2 líneas de contexto
    diff = difflib.unified_diff(old.split("\n"), new.split("\n"), f"a/{rel}", f"b/{rel}", n=2, lineterm="")
    print("\n".join(diff))
    if args.apply:
        (ROOT / rel).write_text(new, encoding="utf-8")
        print(f"\n✓ escrito: {rel}")
    else:
        print("\n(simulación: no se ha escrito nada; repite con --apply tras aprobarlo)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
