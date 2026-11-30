import reflex as rx
from portafolio.components.heading import section
from portafolio.components.tech_badge import tech_badge
from portafolio.data import Technology


def tech_stack(technologies: list[Technology]) -> rx.Component:
    return section(
        "tecnologias",
        "Stack",
        "Tecnologías",
        rx.flex(*[tech_badge(t, big=True) for t in technologies], wrap="wrap", gap="10px"),
    )
