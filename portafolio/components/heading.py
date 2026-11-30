import reflex as rx
from portafolio.styles.styles import ACCENT, Size


def heading(text: str, h1=False) -> rx.Component:
    return rx.heading(
        text,
        as_="h1" if h1 else "h2",
        size=Size.HUGE.value if h1 else Size.MEDIUM.value,
        weight="bold",
        letter_spacing="-0.02em",
    )


def section(id: str, eyebrow: str, title: str, *children) -> rx.Component:
    """Sección con ancla para la navegación, antetítulo y título."""
    return rx.el.section(
        rx.vstack(
            rx.text(eyebrow.upper(), size="1", weight="bold",
                    color=rx.color(ACCENT, 11), letter_spacing="0.12em"),
            heading(title),
            *children,
            spacing=Size.DEFAULT.value,
            width="100%",
        ),
        id=id,
        width="100%",
    )
