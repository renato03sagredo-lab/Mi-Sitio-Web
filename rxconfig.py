import reflex as rx
from reflex.plugins.sitemap import SitemapPlugin

config = rx.Config(
    app_name="portafolio",
    # El sitio se publica en https://renato03sagredo-lab.github.io/Mi-Sitio-Web/
    frontend_path="/Mi-Sitio-Web",
    disable_plugins=[SitemapPlugin],
    show_built_with_reflex=False,
)
