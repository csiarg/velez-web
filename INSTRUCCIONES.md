# Páginas de Niveles — Instrucciones paso a paso

## Archivos entregados

| Archivo | Qué es |
|---|---|
| `index.html` | Tu home actualizada: tarjetas de nivel clickeables + link "Videos" en menú y footer |
| `nivel-inicial.html` | Página del Nivel Inicial con galería de fotos (solo fotos) |
| `nivel-primario.html` | Página del Nivel Primario con galería de fotos (solo fotos) |
| `nivel-secundario.html` | Página del Nivel Secundario con galería de fotos (solo fotos) |
| `videos.html` | Página de videos con las 3 secciones: Inicial, Primario y Secundario |
| `logo.png` | El logo del colegio (extraído de tu web actual, las páginas nuevas lo usan) |

## Paso 1 — Armar la estructura de carpetas

En la carpeta de tu sitio (la que subís a Netlify), dejá todo así:

```
tu-sitio/
├── index.html            ← reemplazar por el nuevo
├── novedades.html        ← el que ya tenías, no se toca
├── nivel-inicial.html    ← nuevo (solo fotos)
├── nivel-primario.html   ← nuevo (solo fotos)
├── nivel-secundario.html ← nuevo (solo fotos)
├── videos.html           ← nuevo (todos los videos, por nivel)
├── logo.png              ← nuevo
├── fotos/                ← las usan las páginas de nivel
│   ├── inicial/
│   ├── primario/
│   └── secundario/
└── videos/               ← las usa videos.html (solo si subís MP4)
    ├── inicial/
    ├── primario/
    └── secundario/
```

## Paso 2 — Subir a Netlify

1. Entrá a https://app.netlify.com y abrí tu sitio.
2. Andá a la pestaña **Deploys**.
3. Arrastrá la carpeta completa de tu sitio a la zona que dice *"Drag and drop your site folder here"*.
4. Esperá a que diga **Published** y listo.

(Si tu sitio está conectado a GitHub, en cambio: copiá los archivos al repositorio, hacé commit y push, y Netlify publica solo.)

## Paso 3 — Agregar FOTOS (automático, sin tocar código)

Las galerías detectan las fotos solas. Solo tenés que:

1. Renombrar las fotos con números **empezando en 1 y sin saltos**: `1.jpg`, `2.jpg`, `3.jpg`, `4.jpg`...
   (también sirven `.jpeg`, `.png` y `.webp`)
2. Ponerlas en la carpeta del nivel:
   - `fotos/inicial/` → Nivel Inicial
   - `fotos/primario/` → Nivel Primario
   - `fotos/secundario/` → Nivel Secundario
3. Volver a subir la carpeta a Netlify (Paso 2). Listo — aparecen solas en la página.

⚠️ Importante: la numeración no puede tener huecos. Si existe `1.jpg` y `3.jpg` pero no `2.jpg`, la galería se corta en la 1. El orden en pantalla es el del número.

Recomendado: JPG de máximo ~1600px de ancho para que carguen rápido.

## Paso 4 — Agregar VIDEOS (todos van en videos.html)

Los videos de los tres niveles viven en una sola página: `videos.html`, con una sección por nivel.

**MP4 (automático):** igual que las fotos. Renombralos `1.mp4`, `2.mp4`... (sin saltos) y subilos a `videos/inicial/`, `videos/primario/` o `videos/secundario/`. Ideal menos de 50 MB por video. La página los detecta sola.

**YouTube:** acá sí hay que editar una línea. Abrí `videos.html`, buscá (Ctrl+F) `VIDEOS_YOUTUBE` y pegá los IDs en la lista del nivel que corresponda:

```js
const VIDEOS_YOUTUBE = {
  inicial: [
    "AbC123xyz",
  ],
  primario: [],
  secundario: [],
};
```

El ID sale de la URL: en `https://www.youtube.com/watch?v=AbC123xyz` el ID es `AbC123xyz`.

Mientras no haya fotos o videos, cada sección muestra "en construcción" automáticamente.

Se llega a `videos.html` desde: el link "Videos" del menú y del footer, y el botón "🎬 Ver los videos" al final de la galería de cada nivel (que lleva directo a la sección correspondiente).

## Qué cambió en index.html

- Cada tarjeta de nivel es clickeable completa y lleva a su página.
- El link inferior de cada tarjeta ahora dice "Ver fotos y videos →". Los links originales (Consultar vacantes / Plataforma educativa) siguen disponibles dentro de cada página de nivel.
- Nuevo link "Videos" en el menú de navegación y en el footer.
- En el footer, los links de "Educación" apuntan a las páginas nuevas.

## Extras de las páginas nuevas

- Las fotos se abren en pantalla completa (lightbox) con flechas ‹ › y tecla Escape.
- Cada página de nivel tiene: hero con el color del nivel, 4 tarjetas de propuesta (podés editar los textos directamente en el HTML), galería de fotos y botón hacia sus videos.
- Diseño 100% responsive, mismo menú y footer que tu home.
