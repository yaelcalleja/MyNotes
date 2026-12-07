#!/usr/bin/env python3
"""Lista lo que complementar-nota tiene pendiente en un dominio del vault (solo lee).

Uso: python3 -I pendientes.py "<carpeta del dominio>"

Imprime tres grupos: notas con el marcador de Exam Hint, notas vacías y notas
sin sección de Trampa. Se salta diagramas (Excalidraw, Solution Architectures,
Caching Patterns) y la carpeta privada de la universidad.
"""
import sys
from pathlib import Path

MARCADOR = "[colocar exam hint con skill de complementacion]"
SOLO_LECTURA_CARPETAS = {"🏗️ Solution Architectures (Esquema)", "Universidad de Guadalajara"}
SOLO_LECTURA_NOTAS = {"Caching Patterns (Estrategias).md"}


def es_diagrama(p: Path, texto: str) -> bool:
    if any(parte in SOLO_LECTURA_CARPETAS for parte in p.parts):
        return True
    if p.name in SOLO_LECTURA_NOTAS:
        return True
    return "excalidraw-plugin" in texto[:500]


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    raiz = Path(sys.argv[1])
    if not raiz.is_dir():
        print(f"No existe la carpeta: {raiz}")
        return 2
    marcador, vacias, sin_trampa = [], [], []
    for p in sorted(raiz.rglob("*.md")):
        texto = p.read_text(encoding="utf-8", errors="replace")
        if es_diagrama(p, texto) or p.name.startswith("00 - MOC"):
            continue
        rel = p.relative_to(raiz)
        if not texto.strip():
            vacias.append(rel)
        elif MARCADOR in texto:
            marcador.append(rel)
        elif not any(k in texto.lower() for k in ("trampa", "exam hint", "examen")):
            sin_trampa.append(rel)
    for titulo, lista in (("Marcador de Exam Hint", marcador), ("Notas vacías", vacias), ("Sin sección de Trampa", sin_trampa)):
        print(f"## {titulo} ({len(lista)})")
        for r in lista:
            print(f"- {r}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
