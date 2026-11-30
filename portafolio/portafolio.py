import reflex as rx
from portafolio import data
from portafolio.styles.styles import ACCENT, BASE_STYLE, MAX_WIDTH, STYLESHEETS
from portafolio.views.about import about
from portafolio.views.footer import contact, footer
from portafolio.views.header import header
from portafolio.views.info import info
from portafolio.views.navbar import navbar
from portafolio.views.projects import projects
from portafolio.views.services import services
from portafolio.views.tech_stack import tech_stack

DATA = data.data


def index() -> rx.Component:
    return rx.box(
        navbar(DATA),
        rx.vstack(
            header(DATA),
            about(DATA),
            tech_stack(DATA.technologies),
            projects(DATA.projects),
            services(DATA.services),
            info("experiencia", "Trayectoria", "Experiencia", DATA.experience),
            info("formacion", "Estudios", "Formación", DATA.training),
            contact(DATA),
            footer(DATA),
            spacing="9",
            padding_x="1.5em",
            padding_bottom="2em",
            max_width=MAX_WIDTH,
            margin_x="auto",
            width="100%",
        ),
        width="100%",
        overflow_x="clip",
    )


app = rx.App(
    enable_state=False,  # sitio 100 % estático: sin backend ni websocket
    stylesheets=STYLESHEETS,
    style=BASE_STYLE,
    theme=rx.theme(appearance="dark", accent_color=ACCENT, radius="large", gray_color="slate"),
)

app.add_page(
    index,
    title=DATA.title,
    description=DATA.description,
    image=DATA.image,
    meta=[
        {"property": "og:title", "content": DATA.title},
        {"property": "og:description", "content": DATA.description},
        {"property": "og:image", "content": DATA.image},
        {"name": "theme-color", "content": "#4f46e5"},
    ],
)
