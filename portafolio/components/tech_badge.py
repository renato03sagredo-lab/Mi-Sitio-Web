import reflex as rx
from portafolio.data import Technology


def tech_icon(tech: Technology, size=16) -> rx.Component:
    if tech.lucide:
        return rx.icon(tech.lucide, size=size)
    return rx.el.i(class_name=tech.icon, font_size=f"{size}px")


def tech_badge(tech: Technology, big=False) -> rx.Component:
    if big:
        return rx.badge(
            tech_icon(tech, 22),
            rx.text(tech.name),
            size="3",
            variant="surface",
            radius="full",
            padding_x="14px",
            padding_y="7px",
            gap="8px",
        )
    return rx.badge(
        tech_icon(tech, 13),
        tech.name,
        size="1",
        variant="soft",
        color_scheme="gray",
        radius="full",
        gap="5px",
    )
