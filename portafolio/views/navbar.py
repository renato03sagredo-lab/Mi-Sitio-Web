import reflex as rx
from portafolio.data import Data
from portafolio.styles.styles import ACCENT, MAX_WIDTH

LINKS = [
    ("Sobre mí", "#sobre-mi"),
    ("Proyectos", "#proyectos"),
    ("Servicios", "#servicios"),
    ("Experiencia", "#experiencia"),
    ("Contacto", "#contacto"),
]


def navbar(data: Data) -> rx.Component:
    initials = "".join(w[0] for w in data.name.split()[:2])
    return rx.box(
        rx.hstack(
            rx.link(
                rx.hstack(
                    rx.center(
                        initials,
                        width="34px",
                        height="34px",
                        border_radius="10px",
                        background=rx.color(ACCENT, 9),
                        color="white",
                        font_weight="800",
                        font_size="14px",
                    ),
                    rx.text(data.name, weight="bold"),
                    align="center",
                ),
                href="#inicio",
                underline="none",
                color="inherit",
            ),
            rx.spacer(),
            rx.hstack(
                *[
                    rx.link(
                        text,
                        href=href,
                        color_scheme="gray",
                        high_contrast=True,
                        size="2",
                        weight="medium",
                        underline="none",
                        _hover={"color": rx.color(ACCENT, 11)},
                    )
                    for text, href in LINKS
                ],
                spacing="5",
                display=["none", "none", "flex"],
            ),
            rx.color_mode.button(variant="ghost", size="2"),
            align="center",
            width="100%",
            max_width=MAX_WIDTH,
            margin_x="auto",
            padding_x="1.5em",
            padding_y="0.8em",
        ),
        position="sticky",
        top="0",
        z_index="10",
        width="100%",
        backdrop_filter="blur(12px)",
        background=rx.color("gray", 1, alpha=True),
        border_bottom=f"1px solid {rx.color('gray', 4)}",
    )
