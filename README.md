# Portafolio · Renato Sagredo

Portafolio personal publicado en **https://renato03sagredo-lab.github.io**

Desarrollado con [Python](https://python.org) y [Reflex](https://reflex.dev), exportado como sitio estático (HTML, CSS y JS) y publicado con GitHub Pages.

Basado en la plantilla [portafolio-template](https://github.com/mouredev/portafolio-template) de MoureDev (licencia Apache 2.0), con un rediseño completo: barra de navegación, modo claro/oscuro, tarjetas de proyecto con capturas, sección de servicios, contacto y compatibilidad con Reflex 0.11.

## Editar el contenido

Todo el texto del portafolio está en [`assets/data/data.json`](assets/data/data.json): datos personales, tecnologías, proyectos, servicios, experiencia y formación. Las imágenes van en `assets/` (capturas de proyectos en `assets/projects/`).

Los iconos de tecnologías usan [Devicon](https://devicon.dev) (`"icon"`) o [Lucide](https://lucide.dev/icons) (`"lucide"`).

## Ejecutar en local

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt   # en Linux/macOS: .venv/bin/pip
.venv/Scripts/reflex run
```

Abre http://localhost:3000

## Publicar cambios

```bash
bash build.sh        # regenera la carpeta docs/
git add -A
git commit -m "Actualiza portafolio"
git push
```

GitHub Pages sirve la carpeta `docs/` de la rama `main`.
