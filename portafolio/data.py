import json
from dataclasses import dataclass, field
from pathlib import Path

import reflex as rx

_BASE = rx.config.get_config().frontend_path.rstrip("/")


def asset(path: str) -> str:
    """Antepone la ruta base del sitio (p. ej. /Mi-Sitio-Web) a las imágenes locales."""
    if path.startswith("/") and not path.startswith(_BASE + "/"):
        return _BASE + path
    return path


@dataclass
class Media:
    email: str
    cv: str = ""
    github: str = ""
    linkedin: str = ""


@dataclass
class Technology:
    name: str
    icon: str = ""    # clase de Devicon (https://devicon.dev)
    lucide: str = ""  # alternativa: icono de Lucide (https://lucide.dev)


@dataclass
class Language:
    name: str
    level: str


@dataclass
class Info:
    icon: str
    title: str
    subtitle: str
    description: str
    date: str = ""
    certificate: str = ""
    technologies: list[Technology] = field(default_factory=list)
    image: str = ""
    url: str = ""
    github: str = ""

    def __post_init__(self):
        self.technologies = [Technology(**t) for t in self.technologies]


@dataclass
class Service:
    icon: str
    title: str
    subtitle: str
    items: list[str]


@dataclass
class Data:
    title: str
    description: str
    image: str
    avatar: str
    name: str
    skill: str
    headline: str
    location: str
    availability: str
    media: Media
    about_title: str
    about: list[str]
    languages: list[Language]
    soft_skills: list[str]
    technologies: list[Technology]
    projects: list[Info]
    services: list[Service]
    experience: list[Info]
    training: list[Info]

    def __post_init__(self):
        self.media = Media(**self.media)
        self.languages = [Language(**x) for x in self.languages]
        self.technologies = [Technology(**x) for x in self.technologies]
        self.projects = [Info(**x) for x in self.projects]
        self.services = [Service(**x) for x in self.services]
        self.experience = [Info(**x) for x in self.experience]
        self.training = [Info(**x) for x in self.training]


_path = Path(__file__).resolve().parent.parent / "assets" / "data" / "data.json"
data = Data(**json.loads(_path.read_text(encoding="utf-8")))
