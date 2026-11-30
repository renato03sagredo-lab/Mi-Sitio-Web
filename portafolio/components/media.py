import reflex as rx
from portafolio.components.icon_button import icon_button
from portafolio.data import Media
from portafolio.styles.styles import Size


def _devicon(name: str) -> rx.Component:
    return rx.el.i(class_name=name, font_size="18px")


def media(data: Media, center=False) -> rx.Component:
    links = [icon_button("mail", f"mailto:{data.email}", "Contáctame", solid=True)]
    if data.cv:
        links.append(icon_button("file-down", data.cv, "Descargar CV"))
    if data.github:
        links.append(icon_button(_devicon("devicon-github-original"), data.github, "GitHub"))
    if data.linkedin:
        links.append(icon_button(_devicon("devicon-linkedin-plain"), data.linkedin, "LinkedIn"))
    return rx.flex(
        *links,
        spacing=Size.SMALL.value,
        wrap="wrap",
        align="center",
        justify=rx.breakpoints(initial="center", md="center" if center else "start"),
    )
