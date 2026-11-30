import reflex as rx
from portafolio.components.heading import section
from portafolio.components.icon_badge import icon_badge
from portafolio.data import Service
from portafolio.styles.styles import ACCENT, CARD_STYLE


def service_card(s: Service) -> rx.Component:
    return rx.vstack(
        icon_badge(s.icon),
        rx.heading(s.title, as_="h3", size="4"),
        rx.text(s.subtitle, size="2", color=rx.color(ACCENT, 11), weight="medium"),
        rx.vstack(
            *[
                rx.hstack(
                    rx.icon("check", size=16, color=rx.color(ACCENT, 10),
                            flex_shrink="0", margin_top="3px"),
                    rx.text(item, size="2", color=rx.color("gray", 11)),
                    align="start",
                )
                for item in s.items
            ],
            spacing="2",
        ),
        spacing="3",
        padding="1.5em",
        style=CARD_STYLE,
    )


def services(items: list[Service]) -> rx.Component:
    return section(
        "servicios",
        "Qué ofrezco",
        "Servicios",
        rx.grid(
            *[service_card(s) for s in items],
            columns=rx.breakpoints(initial="1", md="3"),
            gap="1.5em",
            width="100%",
        ),
    )
