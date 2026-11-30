from enum import Enum
import reflex as rx

MAX_WIDTH = "1000px"
IMAGE_HEIGHT = "200px"
ACCENT = "indigo"  # mismo color que el CV


class EmSize(Enum):
    DEFAULT = "1em"
    MEDIUM = "2em"
    BIG = "4em"


class Size(Enum):
    ZERO = "0"
    SMALL = "2"
    DEFAULT = "4"
    MEDIUM = "6"
    BIG = "8"
    HUGE = "9"


STYLESHEETS = [
    "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/devicon.min.css",
    "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
    "/styles.css",
]

BASE_STYLE = {
    "font_family": "Inter, system-ui, sans-serif",
    rx.button: {"cursor": "pointer"},
}

# Tarjeta con borde suave que se eleva al pasar el ratón
CARD_STYLE = {
    "border": f"1px solid {rx.color('gray', 5)}",
    "background": rx.color("gray", 2),
    "border_radius": "16px",
    "transition": "transform .2s ease, border-color .2s ease, box-shadow .2s ease",
    "_hover": {
        "transform": "translateY(-4px)",
        "border_color": rx.color(ACCENT, 8),
        "box_shadow": f"0 12px 32px -12px {rx.color(ACCENT, 6)}",
    },
}
