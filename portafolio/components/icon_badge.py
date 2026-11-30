import reflex as rx


def icon_badge(icon: str) -> rx.Component:
    return rx.badge(
        rx.icon(icon, size=26),
        aspect_ratio="1",
        variant="soft",
        radius="large",
        padding="10px",
        flex_shrink="0",
        align_self="start",
    )
