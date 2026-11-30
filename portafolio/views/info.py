import reflex as rx
from portafolio.components.heading import section
from portafolio.components.icon_badge import icon_badge
from portafolio.components.icon_button import icon_button
from portafolio.data import Info
from portafolio.styles.styles import CARD_STYLE


def info_item(item: Info) -> rx.Component:
    return rx.flex(
        icon_badge(item.icon),
        rx.vstack(
            rx.flex(
                rx.vstack(
                    rx.text(item.title, weight="bold", size="4"),
                    rx.text(item.subtitle, size="2", color=rx.color("gray", 11)),
                    spacing="1",
                ),
                rx.spacer(),
                rx.badge(item.date, radius="full", variant="soft") if item.date else rx.fragment(),
                width="100%",
                gap="2",
                direction=rx.breakpoints(initial="column", sm="row"),
                align="start",
            ),
            rx.text(item.description, size="2", color=rx.color("gray", 11), line_height="1.6"),
            icon_button("shield-check", item.certificate, "Certificado")
            if item.certificate else rx.fragment(),
            spacing="2",
            width="100%",
        ),
        gap="1em",
        padding="1.25em",
        width="100%",
        style=CARD_STYLE,
    )


def info(id: str, eyebrow: str, title: str, items: list[Info]) -> rx.Component:
    return section(
        id,
        eyebrow,
        title,
        rx.vstack(*[info_item(i) for i in items], spacing="3", width="100%"),
    )
