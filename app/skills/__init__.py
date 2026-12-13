"""Registro de skills. Agrega aqui cada skill nueva."""

from app.skills import chat, resumir
from app.skills.base import Skill

SKILLS: dict[str, Skill] = {
    skill.name: skill
    for skill in (
        resumir.SKILL,
        chat.SKILL,
    )
}


def get_skill(name: str) -> Skill:
    try:
        return SKILLS[name]
    except KeyError:
        raise KeyError(f"Skill desconocida {name!r}. Disponibles: {sorted(SKILLS)}") from None
