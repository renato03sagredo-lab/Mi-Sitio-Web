import reflex as rx
from portafolio.components.media import media
from portafolio.data import Data
from portafolio.styles.styles import ACCENT


def contact(data: Data) -> rx.Component:
    return rx.el.section(
        rx.vstack(
            rx.heading("¿Tienes un proyecto en mente?", as_="h2", size="7", text_align="center"),
            rx.text(
                "Cuéntame tu idea y te respondo con una propuesta clara de alcance, plazos y presupuesto.",
                color=rx.color("gray", 11),
                text_align="center",
                max_width="32em",
            ),
            rx.link(
                data.media.email,
                href=f"mailto:{data.media.email}",
                size="4",
                weight="bold",
                color=rx.color(ACCENT, 11),
            ),
            media(data.media, center=True),
            align="center",
            spacing="4",
            padding=["2em", "3em"],
            border_radius="20px",
            border=f"1px solid {rx.color(ACCENT, 6)}",
            background=f"linear-gradient(135deg, {rx.color(ACCENT, 3)}, {rx.color('cyan', 2)})",
        ),
        id="contacto",
        width="100%",
    )


def footer(data: Data) -> rx.Component:
    return rx.flex(
        rx.text(f"© 2026 {data.name} · {data.location}", size="2", color=rx.color("gray", 10)),
        rx.spacer(),
        rx.link("Volver arriba ↑", href="#inicio", size="2", color_scheme="gray"),
        width="100%",
        direction=rx.breakpoints(initial="column", sm="row"),
        align="center",
        gap="2",
        padding_top="1.5em",
        border_top=f"1px solid {rx.color('gray', 4)}",
    )
