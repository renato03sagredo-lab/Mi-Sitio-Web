import reflex as rx
from portafolio.components.heading import section
from portafolio.components.icon_button import icon_button
from portafolio.components.tech_badge import tech_badge
from portafolio.data import Info, asset
from portafolio.styles.styles import CARD_STYLE, IMAGE_HEIGHT


def _image(p: Info) -> rx.Component:
    if not p.image:
        return rx.fragment()
    return rx.link(
        rx.box(
            rx.image(
                src=asset(p.image),
                alt=f"Captura de {p.title}",
                width="100%",
                height=IMAGE_HEIGHT,
                object_fit="cover",
                object_position="top",
                class_name="project-img",
            ),
            overflow="hidden",
            border_bottom=f"1px solid {rx.color('gray', 5)}",
            width="100%",
        ),
        href=p.url or p.github,
        is_external=True,
        width="100%",
    )


def project_card(p: Info) -> rx.Component:
    buttons = []
    if p.url:
        buttons.append(icon_button("external-link", p.url, "Ver demo", solid=True))
    if p.github:
        buttons.append(
            icon_button(rx.el.i(class_name="devicon-github-original", font_size="16px"),
                        p.github, "Código")
        )
    return rx.vstack(
        _image(p),
        rx.vstack(
            rx.text(p.subtitle, size="1", weight="bold", color=rx.color("gray", 10)),
            rx.heading(p.title, as_="h3", size="5"),
            rx.text(p.description, size="2", color=rx.color("gray", 11), line_height="1.6"),
            rx.flex(*[tech_badge(t) for t in p.technologies], wrap="wrap", gap="6px"),
            rx.spacer(),
            rx.hstack(*buttons, spacing="2", padding_top="0.5em"),
            spacing="3",
            padding="1.25em",
            flex_grow="1",
            width="100%",
        ),
        spacing="0",
        overflow="hidden",
        height="100%",
        class_name="project-card",
        style=CARD_STYLE,
    )


def projects(items: list[Info]) -> rx.Component:
    return section(
        "proyectos",
        "Portafolio",
        "Proyectos destacados",
        rx.grid(
            *[project_card(p) for p in items],
            columns=rx.breakpoints(initial="1", sm="2"),
            gap="1.5em",
            width="100%",
        ),
    )
