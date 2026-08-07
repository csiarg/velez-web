# -*- coding: utf-8 -*-
"""Genera las 3 páginas de nivel del Colegio Vélez Sarsfield."""
import io

BASE_CSS = io.open('base_css.txt', encoding='utf-8').read()

EXTRA_CSS = """
  /* ─── PAGE HERO (nivel) ─── */
  .page-hero {
    padding: 150px 5% 70px;
    position: relative; overflow: hidden;
  }
  .page-hero.inicial { background: linear-gradient(135deg, var(--green-pale) 0%, var(--white) 60%); border-bottom: 4px solid var(--green); }
  .page-hero.primaria { background: linear-gradient(135deg, var(--red-pale) 0%, var(--white) 60%); border-bottom: 4px solid var(--red); }
  .page-hero.secundaria { background: linear-gradient(135deg, var(--green-pale) 0%, var(--white) 60%); border-bottom: 4px solid var(--green-dark); }
  .page-hero-circle {
    position: absolute; right: -100px; top: -100px;
    width: 420px; height: 420px; border-radius: 50%;
    pointer-events: none;
  }
  .page-hero.inicial .page-hero-circle { background: radial-gradient(circle, rgba(26,122,60,0.10) 0%, transparent 70%); }
  .page-hero.primaria .page-hero-circle { background: radial-gradient(circle, rgba(208,2,27,0.08) 0%, transparent 70%); }
  .page-hero.secundaria .page-hero-circle { background: radial-gradient(circle, rgba(15,82,41,0.10) 0%, transparent 70%); }
  .page-hero-inner { max-width: 1100px; margin: 0 auto; position: relative; z-index: 1; }
  .breadcrumb { font-size: 13px; color: var(--text-muted); margin-bottom: 22px; }
  .breadcrumb a { color: var(--text-muted); text-decoration: none; }
  .breadcrumb a:hover { color: var(--red); }
  .page-hero-icon { width: 64px; height: 64px; border-radius: 16px; display: flex; align-items: center; justify-content: center; font-size: 30px; margin-bottom: 20px; }
  .page-hero-icon.inicial, .page-hero-icon.secundaria { background: var(--green-pale); border: 1px solid rgba(26,122,60,0.2); }
  .page-hero-icon.primaria { background: var(--red-pale); border: 1px solid rgba(208,2,27,0.2); }
  .page-hero h1 { font-size: clamp(2.2rem, 4.5vw, 3.4rem); font-weight: 800; letter-spacing: -1px; line-height: 1.1; margin-bottom: 16px; }
  .page-hero h1 .accent-g { color: var(--green); }
  .page-hero h1 .accent-r { color: var(--red); }
  .page-hero-desc { font-family: 'Lora', serif; font-style: italic; font-size: 1.05rem; color: var(--text-muted); line-height: 1.75; max-width: 640px; margin-bottom: 28px; }
  .page-hero-actions { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }

  /* ─── INFO NIVEL ─── */
  .nivel-info { background: var(--white); padding: 70px 5%; }
  .nivel-info-inner { max-width: 1100px; margin: 0 auto; }
  .nivel-info-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px,1fr)); gap: 18px; margin-top: 40px; }
  .info-card { background: var(--off-white); border: 1.5px solid var(--gray-light); border-radius: var(--radius); padding: 26px; transition: all 0.25s; }
  .info-card:hover { transform: translateY(-4px); box-shadow: 0 12px 32px rgba(0,0,0,0.06); }
  .info-card .ic-emoji { font-size: 26px; margin-bottom: 12px; }
  .info-card h4 { font-size: 0.95rem; font-weight: 700; margin-bottom: 6px; }
  .info-card p { font-size: 0.85rem; color: var(--text-muted); line-height: 1.65; }

  /* ─── GALERÍA ─── */
  .galeria { background: var(--off-white); padding: 80px 5%; }
  .galeria-inner { max-width: 1100px; margin: 0 auto; }
  .galeria-grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(220px,1fr));
    gap: 14px; margin-top: 40px;
  }
  .galeria-item {
    position: relative; border-radius: 12px; overflow: hidden; cursor: pointer;
    aspect-ratio: 4/3; background: var(--gray-light);
    border: 1.5px solid var(--gray-light); transition: all 0.3s;
  }
  .galeria-item img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s; display: block; }
  .galeria-item:hover img { transform: scale(1.06); }
  .galeria-item:hover { box-shadow: 0 14px 36px rgba(0,0,0,0.14); }
  .galeria-item .cap {
    position: absolute; left: 0; right: 0; bottom: 0;
    background: linear-gradient(transparent, rgba(0,0,0,0.65));
    color: var(--white); font-size: 12px; font-weight: 600;
    padding: 26px 12px 10px; opacity: 0; transition: opacity 0.3s;
  }
  .galeria-item:hover .cap { opacity: 1; }

  /* ─── VIDEOS ─── */
  .videos { padding: 80px 5%; }
  .videos:nth-of-type(odd) { background: var(--off-white); }
  .videos-inner { max-width: 1100px; margin: 0 auto; }
  .videos-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px,1fr)); gap: 20px; margin-top: 40px; }
  .video-item { border-radius: var(--radius); overflow: hidden; background: #000; aspect-ratio: 16/9; border: 1.5px solid var(--gray-light); }
  .video-item iframe, .video-item video { width: 100%; height: 100%; border: none; display: block; }
  .ver-videos { margin-top: 36px; text-align: center; }
  .ver-videos a {
    display: inline-flex; align-items: center; gap: 8px;
    border: 2px solid var(--red); color: var(--red);
    padding: 12px 26px; border-radius: 50px;
    font-weight: 700; font-size: 14px; text-decoration: none; transition: all 0.3s;
  }
  .ver-videos a:hover { background: var(--red); color: var(--white); transform: translateY(-2px); }

  /* ─── VACÍO ─── */
  .galeria-vacia {
    margin-top: 40px; border: 2px dashed var(--gray); border-radius: var(--radius);
    padding: 60px 20px; text-align: center; color: var(--text-muted);
  }
  .galeria-vacia .ge { font-size: 34px; margin-bottom: 12px; }
  .galeria-vacia strong { display: block; font-size: 1rem; color: var(--text); margin-bottom: 6px; }
  .galeria-vacia p { font-size: 0.85rem; }

  /* ─── LIGHTBOX ─── */
  .lightbox {
    position: fixed; inset: 0; z-index: 2000;
    background: rgba(10,12,20,0.94);
    display: none; align-items: center; justify-content: center;
  }
  .lightbox.open { display: flex; }
  .lightbox img { max-width: 90vw; max-height: 84vh; border-radius: 8px; box-shadow: 0 20px 80px rgba(0,0,0,0.6); }
  .lb-cap { position: absolute; bottom: 26px; left: 50%; transform: translateX(-50%); color: rgba(255,255,255,0.85); font-size: 14px; text-align: center; max-width: 80vw; }
  .lb-btn {
    position: absolute; top: 50%; transform: translateY(-50%);
    background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.25);
    color: var(--white); font-size: 22px; width: 48px; height: 48px; border-radius: 50%;
    cursor: pointer; display: flex; align-items: center; justify-content: center; transition: background 0.2s;
  }
  .lb-btn:hover { background: rgba(255,255,255,0.25); }
  .lb-prev { left: 20px; } .lb-next { right: 20px; }
  .lb-close { position: absolute; top: 20px; right: 24px; font-size: 20px; width: 44px; height: 44px; top: 20px; transform: none; }
  @media(max-width:600px){ .lb-prev{left:8px;} .lb-next{right:8px;} .page-hero{padding:120px 5% 50px;} }
"""

NAV = """<!-- NAV -->
<nav>
  <a href="index.html" class="nav-logo">
    <img src="logo.png" alt="Colegio Vélez Sarsfield">
    <div class="nav-logo-text">
      <strong>Colegio Vélez Sarsfield</strong>
      <span>Paso del Rey · Desde hace 35 años</span>
    </div>
  </a>
  <ul class="nav-links">
    <li><a href="index.html#niveles">Niveles</a></li>
    <li><a href="videos.html">Videos</a></li>
    <li><a href="index.html#propuesta">Institucional</a></li>
    <li><a href="index.html#talleres">Talleres</a></li>
    <li><a href="index.html#plataformas">Plataformas</a></li>
    <li><a href="index.html#contacto">Contacto</a></li>
    <li><a href="novedades.html" style="background:var(--green);color:var(--white) !important;font-weight:700 !important;padding:9px 18px !important;border-radius:50px !important;display:inline-flex;align-items:center;gap:6px;">Novedades</a></li>
    <li><a href="https://forms.gle/dJYCPwKSMwDXs3s3A" class="nav-cta" target="_blank">Inscribirme</a></li>
  </ul>
  <div class="nav-social">
    <a href="https://www.facebook.com/ColegioVelezSarsfield1/" target="_blank">f</a>
    <a href="https://www.instagram.com/colegiovelezsarsfield/" target="_blank">ig</a>
    <a href="https://www.youtube.com/channel/UCP1aa9I61vn-5VakVBHflHQ" target="_blank">▶</a>
  </div>
  <div class="hamburger" onclick="toggleMenu()"><span></span><span></span><span></span></div>
</nav>"""

FOOTER = """<!-- FOOTER -->
<footer>
  <div class="footer-top">
    <div class="footer-brand">
      <img src="logo.png" alt="Colegio Vélez Sarsfield">
      <p>Una institución educativa gestionada por docentes, comprometida con la formación integral de nuestra comunidad en Paso del Rey.</p>
    </div>
    <div class="footer-col">
      <h4>Institución</h4>
      <ul>
        <li><a href="index.html#propuesta">Institucional</a></li>
        <li><a href="https://www.colegiovelezsarsfield.net/lineamiento-pedagogico" target="_blank">Proyecto 2026</a></li>
        <li><a href="https://docs.google.com/forms/d/e/1FAIpQLSeb3fJIaASbdC8oYN6k603tJodBOGeMijMCICbOA0Pvx6Hmkg/viewform" target="_blank">Trabajá con nosotros</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Educación</h4>
      <ul>
        <li><a href="nivel-inicial.html">Nivel Inicial</a></li>
        <li><a href="nivel-primario.html">Nivel Primario</a></li>
        <li><a href="nivel-secundario.html">Nivel Secundario</a></li>
        <li><a href="videos.html">Videos</a></li>
        <li><a href="index.html#talleres">Talleres</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Accesos rápidos</h4>
      <ul>
        <li><a href="https://forms.gle/dJYCPwKSMwDXs3s3A" target="_blank">Inscripciones 2026 / 2027</a></li>
        <li><a href="https://estela.santillana.com/" target="_blank">Plataforma Primaria</a></li>
        <li><a href="https://colegiovelezsarsfield.com/plataforma/login/index.php" target="_blank">Plataforma Secundaria</a></li>
        <li><a href="https://siropagos.bancoroela.com.ar/" target="_blank">Pago de cuotas</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 <span class="footer-r">Colegio Vélez Sarsfield</span> · Paso del Rey, Buenos Aires</span>
    <span>Diseño: <a href="https://www.csiarg.com.ar" target="_blank" style="color:var(--green-light);font-weight:600;text-decoration:none;">Soluciones Informáticas</a></span>
  </div>
</footer>

<a href="https://wa.me/541123456789" class="wa-float" target="_blank" title="WhatsApp">💬</a>"""

SCRIPT = """<script>
/* ════════════════════════════════════════════════════════════════
   GALERÍA AUTOMÁTICA — no hace falta editar nada
   ────────────────────────────────────────────────────────────────
   Subí las fotos a la carpeta  fotos/__CARPETA__/  con
   nombres numerados desde 1, sin saltos:
     1.jpg, 2.jpg, 3.jpg ...   (también sirven .jpeg, .png y .webp)
   La página las detecta y las muestra sola.
   ════════════════════════════════════════════════════════════════ */

const CARPETA_FOTOS = "fotos/__CARPETA__";
const MAX_ITEMS = 300;

const fotos = [];
const gGrid = document.getElementById('galeria-grid');
const gVacia = document.getElementById('galeria-vacia');

function probarImagen(cands){
  return new Promise(res => {
    let k = 0;
    const next = () => {
      if (k >= cands.length) return res(null);
      const im = new Image();
      im.onload = () => res(cands[k]);
      im.onerror = () => { k++; next(); };
      im.src = cands[k];
    };
    next();
  });
}

async function cargarFotos(){
  for (let i = 1; i <= MAX_ITEMS; i++) {
    const src = await probarImagen([
      CARPETA_FOTOS + '/' + i + '.jpg',
      CARPETA_FOTOS + '/' + i + '.jpeg',
      CARPETA_FOTOS + '/' + i + '.png',
      CARPETA_FOTOS + '/' + i + '.webp',
    ]);
    if (!src) break;
    const idx = fotos.length;
    fotos.push(src);
    gVacia.style.display = 'none';
    const d = document.createElement('div');
    d.className = 'galeria-item';
    d.innerHTML = `<img src="${src}" alt="Foto __NOMBRE__" loading="lazy">`;
    d.addEventListener('click', () => abrirLightbox(idx));
    gGrid.appendChild(d);
  }
}
cargarFotos();

/* Lightbox */
let lbIndex = 0;
const lb = document.getElementById('lightbox');
const lbImg = document.getElementById('lb-img');
function abrirLightbox(i){ lbIndex = i; renderLb(); lb.classList.add('open'); document.body.style.overflow = 'hidden'; }
function cerrarLightbox(){ lb.classList.remove('open'); document.body.style.overflow = ''; }
function moverLb(d){ lbIndex = (lbIndex + d + fotos.length) % fotos.length; renderLb(); }
function renderLb(){ lbImg.src = fotos[lbIndex]; }
lb.addEventListener('click', e => { if (e.target === lb) cerrarLightbox(); });
document.addEventListener('keydown', e => {
  if (!lb.classList.contains('open')) return;
  if (e.key === 'Escape') cerrarLightbox();
  if (e.key === 'ArrowLeft') moverLb(-1);
  if (e.key === 'ArrowRight') moverLb(1);
});

/* Reveal + menú (igual que la home) */
const reveals = document.querySelectorAll('.reveal');
const obs = new IntersectionObserver(entries => {
  entries.forEach(e => { if(e.isIntersecting){ e.target.classList.add('visible'); obs.unobserve(e.target); }});
}, {threshold: 0.1});
reveals.forEach(el => obs.observe(el));

let menuOpen = false;
function toggleMenu() {
  menuOpen = !menuOpen;
  const links = document.querySelector('.nav-links');
  if(menuOpen){
    links.style.cssText = 'display:flex;flex-direction:column;position:fixed;top:72px;left:0;right:0;background:rgba(255,255,255,0.98);padding:20px 5% 30px;gap:4px;border-bottom:2px solid #D0021B;z-index:999;box-shadow:0 8px 24px rgba(0,0,0,0.1);';
    links.querySelectorAll('a').forEach(a => { a.style.color = '#1A1A2E'; });
  } else {
    links.style.cssText = '';
  }
}
document.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => { if(menuOpen) toggleMenu(); }));
</script>"""

NIVELES = [
  {
    "archivo": "nivel-inicial.html",
    "nombre": "Nivel Inicial",
    "carpeta": "inicial",
    "clase": "inicial",
    "accent": "accent-g",
    "label_color": "green",
    "titulo_color": "g",
    "emoji": "🌱",
    "tag": "Sala Multiedad",
    "tag_clase": "inicial",
    "desc": "Primera experiencia escolar con una propuesta lúdica, afectiva y estimulante. Fomentamos la curiosidad, la autonomía y el vínculo con los demás desde los primeros pasos.",
    "cta": '<a href="index.html#contacto" class="btn-green">Consultar vacantes →</a>',
    "info": [
      ("🎨", "Propuesta lúdica", "Aprendemos jugando: arte, música y expresión corporal como puertas al conocimiento."),
      ("💚", "Acompañamiento afectivo", "Docentes que acompañan cada paso con calidez y atención personalizada."),
      ("🧩", "Sala Multiedad", "Un espacio donde los más chicos aprenden de los más grandes y viceversa."),
      ("🌐", "Inglés desde el inicio", "Primer acercamiento al idioma de forma natural y divertida."),
    ],
  },
  {
    "archivo": "nivel-primario.html",
    "nombre": "Nivel Primario",
    "carpeta": "primario",
    "clase": "primaria",
    "accent": "accent-r",
    "label_color": "red",
    "titulo_color": "r",
    "emoji": "📚",
    "tag": "1° a 6° Grado",
    "tag_clase": "primaria",
    "desc": "Formación sólida con plataforma Santillana, inglés intensivo y actividades artísticas. Construimos las bases del aprendizaje para toda la vida.",
    "cta": '<a href="https://estela.santillana.com/" class="btn-red" target="_blank">Plataforma educativa →</a>',
    "info": [
      ("📖", "Plataforma Santillana", "Contenidos digitales, actividades y seguimiento académico en línea."),
      ("🌐", "Inglés intensivo", "Carga horaria ampliada para un dominio real del idioma."),
      ("🎭", "Actividades artísticas", "Música, plástica y teatro como parte de la formación integral."),
      ("✏️", "Bases sólidas", "Lectoescritura y matemática con acompañamiento personalizado."),
    ],
  },
  {
    "archivo": "nivel-secundario.html",
    "nombre": "Nivel Secundario",
    "carpeta": "secundario",
    "clase": "secundaria",
    "accent": "accent-g",
    "label_color": "green",
    "titulo_color": "g",
    "emoji": "🎓",
    "tag": "1° a 6° Año",
    "tag_clase": "secundaria",
    "desc": "Preparación integral para el ingreso universitario. Plataforma propia, talleres especializados y orientación personalizada para cada alumno.",
    "cta": '<a href="https://colegiovelezsarsfield.com/plataforma/login/index.php" class="btn-green" target="_blank">Plataforma educativa →</a>',
    "info": [
      ("🎯", "Ingreso universitario", "Preparación académica orientada a la continuidad de los estudios superiores."),
      ("💻", "Plataforma propia", "Campus virtual con aula, tareas, calificaciones y comunicación con docentes."),
      ("🔬", "Talleres especializados", "Espacios de profundización según intereses y orientación."),
      ("🧭", "Orientación personalizada", "Acompañamiento vocacional y tutorías para cada alumno."),
    ],
  },
]

PAGE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{nombre} | Colegio Vélez Sarsfield</title>
<meta name="description" content="{desc}">
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>

{nav}

<!-- HERO DEL NIVEL -->
<header class="page-hero {clase}">
  <div class="page-hero-circle"></div>
  <div class="page-hero-inner">
    <div class="breadcrumb"><a href="index.html">Inicio</a> · <a href="index.html#niveles">Niveles</a> · {nombre}</div>
    <div class="page-hero-icon {clase}">{emoji}</div>
    <h1><span class="{accent}">{nombre}</span></h1>
    <p class="page-hero-desc">{desc}</p>
    <div class="page-hero-actions">
      <span class="nivel-tag {tag_clase}">{tag}</span>
      {cta}
    </div>
  </div>
</header>

<!-- INFO -->
<section class="nivel-info">
  <div class="nivel-info-inner">
    <div class="section-label {label_color}">Nuestra propuesta</div>
    <h2 class="section-title">Así se vive el <span class="{titulo_color}">{nombre}</span></h2>
    <div class="nivel-info-grid">
{info_cards}
    </div>
  </div>
</section>

<!-- GALERÍA DE FOTOS -->
<section class="galeria" id="fotos">
  <div class="galeria-inner">
    <div class="section-label {label_color}">Galería</div>
    <h2 class="section-title">Fotos del <span class="{titulo_color}">{nombre}</span></h2>
    <p class="section-desc">Momentos que reflejan el día a día de nuestros alumnos.</p>
    <div class="galeria-grid" id="galeria-grid"></div>
    <div class="galeria-vacia" id="galeria-vacia">
      <div class="ge">📷</div>
      <strong>Galería en construcción</strong>
      <p>Muy pronto vas a poder ver acá las fotos del {nombre}.</p>
    </div>
    <div class="ver-videos"><a href="videos.html#{clase}">🎬 Ver los videos del {nombre} →</a></div>
  </div>
</section>

<div class="flag-divider"></div>

{footer}

<!-- LIGHTBOX -->
<div class="lightbox" id="lightbox">
  <button class="lb-btn lb-close" onclick="cerrarLightbox()" title="Cerrar">✕</button>
  <button class="lb-btn lb-prev" onclick="moverLb(-1)" title="Anterior">‹</button>
  <img id="lb-img" src="" alt="">
  <button class="lb-btn lb-next" onclick="moverLb(1)" title="Siguiente">›</button>
  <div class="lb-cap" id="lb-cap"></div>
</div>

{script}
</body>
</html>
"""

VIDEOS_PAGE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Videos | Colegio Vélez Sarsfield</title>
<meta name="description" content="Videos del Colegio Vélez Sarsfield: Nivel Inicial, Primario y Secundario.">
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>

{nav}

<!-- HERO -->
<header class="page-hero primaria">
  <div class="page-hero-circle"></div>
  <div class="page-hero-inner">
    <div class="breadcrumb"><a href="index.html">Inicio</a> · Videos</div>
    <div class="page-hero-icon primaria">🎬</div>
    <h1>Nuestros <span class="accent-r">videos</span></h1>
    <p class="page-hero-desc">Actos, muestras, salidas y el día a día de cada nivel del colegio, en movimiento.</p>
  </div>
</header>

<!-- INICIAL -->
<section class="videos" id="inicial">
  <div class="videos-inner">
    <div class="section-label green">Sala Multiedad</div>
    <h2 class="section-title">Videos del <span class="g">Nivel Inicial</span></h2>
    <div class="videos-grid" id="grid-inicial"></div>
    <div class="galeria-vacia" id="vacia-inicial">
      <div class="ge">🎬</div>
      <strong>Videos en construcción</strong>
      <p>Muy pronto vas a poder ver acá los videos del Nivel Inicial.</p>
    </div>
  </div>
</section>

<!-- PRIMARIO -->
<section class="videos" id="primaria">
  <div class="videos-inner">
    <div class="section-label red">1° a 6° Grado</div>
    <h2 class="section-title">Videos del <span class="r">Nivel Primario</span></h2>
    <div class="videos-grid" id="grid-primario"></div>
    <div class="galeria-vacia" id="vacia-primario">
      <div class="ge">🎬</div>
      <strong>Videos en construcción</strong>
      <p>Muy pronto vas a poder ver acá los videos del Nivel Primario.</p>
    </div>
  </div>
</section>

<!-- SECUNDARIO -->
<section class="videos" id="secundaria">
  <div class="videos-inner">
    <div class="section-label green">1° a 6° Año</div>
    <h2 class="section-title">Videos del <span class="g">Nivel Secundario</span></h2>
    <div class="videos-grid" id="grid-secundario"></div>
    <div class="galeria-vacia" id="vacia-secundario">
      <div class="ge">🎬</div>
      <strong>Videos en construcción</strong>
      <p>Muy pronto vas a poder ver acá los videos del Nivel Secundario.</p>
    </div>
  </div>
</section>

<div class="flag-divider"></div>

{footer}

<script>
/* ════════════════════════════════════════════════════════════════
   VIDEOS — cómo cargarlos
   ────────────────────────────────────────────────────────────────
   MP4 (automático): subí los videos numerados desde 1, sin saltos:
     videos/inicial/1.mp4, 2.mp4 ...
     videos/primario/1.mp4, 2.mp4 ...
     videos/secundario/1.mp4, 2.mp4 ...
   La página los detecta sola.

   YOUTUBE: pegá los IDs en la lista del nivel que corresponda.
   En la URL https://www.youtube.com/watch?v=AbC123xyz el ID es AbC123xyz:
     inicial: ["AbC123xyz", "OtroID456"],
   ════════════════════════════════════════════════════════════════ */

const VIDEOS_YOUTUBE = {{
  inicial: [
    // "XXXXXXXXXXX",
  ],
  primario: [
    // "XXXXXXXXXXX",
  ],
  secundario: [
    // "XXXXXXXXXXX",
  ],
}};

/* ──── No hace falta tocar nada debajo de esta línea ──── */

const MAX_ITEMS = 300;
const NIVELES = ['inicial', 'primario', 'secundario'];

function agregarVideo(nivel, html) {{
  document.getElementById('vacia-' + nivel).style.display = 'none';
  const d = document.createElement('div');
  d.className = 'video-item';
  d.innerHTML = html;
  document.getElementById('grid-' + nivel).appendChild(d);
}}

NIVELES.forEach(nivel => {{
  (VIDEOS_YOUTUBE[nivel] || []).forEach(id => {{
    agregarVideo(nivel, `<iframe src="https://www.youtube-nocookie.com/embed/${{id}}" title="Video" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>`);
  }});
}});

async function cargarMp4(nivel) {{
  for (let i = 1; i <= MAX_ITEMS; i++) {{
    const src = 'videos/' + nivel + '/' + i + '.mp4';
    try {{
      const r = await fetch(src, {{ method: 'HEAD' }});
      if (!r.ok) break;
    }} catch(e) {{ break; }}
    agregarVideo(nivel, `<video src="${{src}}" controls preload="metadata"></video>`);
  }}
}}
NIVELES.forEach(cargarMp4);

/* Reveal + menú (igual que la home) */
const reveals = document.querySelectorAll('.reveal');
const obs = new IntersectionObserver(entries => {{
  entries.forEach(e => {{ if(e.isIntersecting){{ e.target.classList.add('visible'); obs.unobserve(e.target); }}}});
}}, {{threshold: 0.1}});
reveals.forEach(el => obs.observe(el));

let menuOpen = false;
function toggleMenu() {{
  menuOpen = !menuOpen;
  const links = document.querySelector('.nav-links');
  if(menuOpen){{
    links.style.cssText = 'display:flex;flex-direction:column;position:fixed;top:72px;left:0;right:0;background:rgba(255,255,255,0.98);padding:20px 5% 30px;gap:4px;border-bottom:2px solid #D0021B;z-index:999;box-shadow:0 8px 24px rgba(0,0,0,0.1);';
    links.querySelectorAll('a').forEach(a => {{ a.style.color = '#1A1A2E'; }});
  }} else {{
    links.style.cssText = '';
  }}
}}
document.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => {{ if(menuOpen) toggleMenu(); }}));
</script>
</body>
</html>
"""

io.open("videos.html", "w", encoding="utf-8").write(
    VIDEOS_PAGE.format(css=BASE_CSS + EXTRA_CSS, nav=NAV, footer=FOOTER)
)
print("OK videos.html")

for n in NIVELES:
    info_cards = "\n".join(
        '      <div class="info-card reveal"><div class="ic-emoji">%s</div><h4>%s</h4><p>%s</p></div>' % c
        for c in n["info"]
    )
    script = SCRIPT.replace("__CARPETA__", n["carpeta"]).replace("__NOMBRE__", n["nombre"])
    html = PAGE.format(
        css=BASE_CSS + EXTRA_CSS,
        nav=NAV, footer=FOOTER, script=script,
        info_cards=info_cards, **{k: v for k, v in n.items() if k != "info"}
    )
    io.open(n["archivo"], "w", encoding="utf-8").write(html)
    print("OK", n["archivo"], len(html), "chars")
