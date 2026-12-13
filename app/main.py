"""CLI minimo para ejecutar skills.

    python -m app.main                     lista las skills
    python -m app.main resumir "texto..."  ejecuta una skill con el texto dado
    python -m app.main --check             solo verifica versiones y modelo

Al arrancar avisa si hay librerias desactualizadas o el modelo no existe
(desactivar con CHECK_UPDATES=0).
"""

import argparse
import json
import os
import sys

from dotenv import load_dotenv

from app.checks import run_checks
from app.skills import SKILLS, get_skill


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Ejecuta una skill del proyecto")
    parser.add_argument("skill", nargs="?", help="nombre de la skill")
    parser.add_argument("texto", nargs="?", help="texto de entrada")
    parser.add_argument("--check", action="store_true", help="solo verificar versiones")
    return parser


def list_skills() -> str:
    width = max(len(name) for name in SKILLS)
    return "\n".join(f"  {name:<{width}}  {skill.description}" for name, skill in SKILLS.items())


def print_warnings() -> None:
    for warning in run_checks():
        print(f"[aviso] {warning}", file=sys.stderr)


def main(argv: list[str] | None = None) -> None:
    load_dotenv()
    args = build_parser().parse_args(argv)

    if args.check:
        warnings = run_checks()
        print("\n".join(f"[aviso] {w}" for w in warnings) if warnings else "Todo actualizado")
        return

    if os.getenv("CHECK_UPDATES", "1") != "0":
        print_warnings()

    if not args.skill:
        print("Skills disponibles:\n" + list_skills())
        return
    if not args.texto:
        raise SystemExit("Falta el texto de entrada")

    result = get_skill(args.skill).run(texto=args.texto)
    if hasattr(result, "model_dump"):
        print(json.dumps(result.model_dump(), ensure_ascii=False, indent=2))
    else:
        print(result)


if __name__ == "__main__":
    main()
