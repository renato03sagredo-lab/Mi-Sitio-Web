import reflex as rx
from portafolio.components.heading import section
from portafolio.data import Data
from portafolio.styles.styles import CARD_STYLE


def _side_card(title: str, icon: str, *children) -> rx.Component:
    return rx.vstack(
        rx.hstack(rx.icon(icon, size=18), rx.text(title, weight="bold"), align="center"),
        *children,
        spacing="3",
        padding="1.25em",
        width="100%",
        style=CARD_STYLE,
    )


def about(data: Data) -> rx.Component:
    return section(
        "sobre-mi",
        "Sobre mí",
        "Tecnología, constancia y trabajo bien hecho",
        rx.grid(
            rx.vstack(
                *[
                    rx.text(p, size="3", color=rx.color("gray", 11), line_height="1.7")
                    for p in data.about
                ],
                spacing="3",
            ),
            rx.vstack(
                _side_card(
                    "Idiomas",
                    "languages",
                    *[
                        rx.hstack(
                            rx.text(lang.name, size="2"),
                            rx.spacer(),
                            rx.badge(lang.level, variant="soft", radius="full"),
                            width="100%",
                        )
                        for lang in data.languages
                    ],
                ),
                _side_card(
                    "Cómo trabajo",
                    "heart-handshake",
                    rx.flex(
                        *[
                            rx.badge(s, variant="outline", color_scheme="gray", radius="full")
                            for s in data.soft_skills
                        ],
                        wrap="wrap",
                        gap="6px",
                    ),
                ),
                spacing="4",
                width="100%",
            ),
            columns=rx.breakpoints(initial="1", md="5fr 3fr"),
            gap="2em",
            width="100%",
        ),
    )
