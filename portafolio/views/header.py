import reflex as rx
from portafolio.components.media import media
from portafolio.data import Data, asset
from portafolio.styles.styles import ACCENT, Size

AVATAR_SIZE = ["200px", "220px", "280px"]


def header(data: Data) -> rx.Component:
    return rx.el.section(
        rx.box(class_name="hero-glow"),
        rx.flex(
            rx.vstack(
                rx.badge(
                    rx.box(class_name="pulse-dot"),
                    data.availability,
                    color_scheme="grass",
                    variant="soft",
                    radius="full",
                    size="2",
                    gap="8px",
                ),
                rx.heading(
                    "Hola, soy ",
                    rx.el.span(data.name.split()[0], class_name="gradient-text"),
                    as_="h1",
                    size="9",
                    weight="bold",
                    letter_spacing="-0.03em",
                ),
                rx.heading(data.skill, as_="h2", size="6", weight="medium",
                           color=rx.color("gray", 11)),
                rx.text(data.headline, size="4", color=rx.color("gray", 11), max_width="32em"),
                rx.hstack(
                    rx.icon("map-pin", size=16),
                    rx.text(data.location, size="2"),
                    color=rx.color("gray", 10),
                    align="center",
                    spacing="1",
                ),
                media(data.media),
                spacing=Size.DEFAULT.value,
                align=rx.breakpoints(initial="center", md="start"),
                text_align=["center", "center", "left"],
            ),
            rx.image(
                src=asset(data.avatar),
                alt=f"Foto de {data.name}",
                width=AVATAR_SIZE,
                height=AVATAR_SIZE,
                min_width=AVATAR_SIZE,
                object_fit="cover",
                object_position="center",
                border_radius="50%",
                border=f"4px solid {rx.color(ACCENT, 9)}",
                box_shadow=f"0 20px 60px -20px {rx.color(ACCENT, 8)}",
            ),
            direction=rx.breakpoints(initial="column-reverse", md="row"),
            align="center",
            justify="between",
            gap="2.5em",
            width="100%",
            class_name="fade-up",
        ),
        id="inicio",
        position="relative",
        width="100%",
        padding_top=["2em", "3em", "4.5em"],
    )
