import reflex as rx


def icon_button(icon, url: str, text="", solid=False, label="") -> rx.Component:
    """Botón con icono. `icon` puede ser un nombre de Lucide o un componente."""
    return rx.link(
        rx.button(
            rx.icon(icon, size=18) if isinstance(icon, str) else icon,
            text,
            variant="solid" if solid else "surface",
            size="3",
            aria_label=label or text,
        ),
        href=url,
        is_external=not url.startswith("#"),
    )
