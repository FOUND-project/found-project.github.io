---
layout: archive
title: "Media"
permalink: /media/
author_profile: false
---
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FOUND — Media & Talks</title>
  <style>
    *, *::before, *::after { margin:0; padding:0; box-sizing:border-box; }

    :root {
      --green-900: #0f2d22;
      --green-800: #1e4034;
      --green-700: #2d5f4d;
      --green-500: #4a8c73;
      --green-200: #c6e2d8;
      --green-50:  #f4faf7;
      --gold:      #d4af37;
      --gold-pale: rgba(212,175,55,.12);
      --text-dark:   #111827;
      --text-medium: #374151;
      --text-light:  #6b7280;
      --white:     #ffffff;
      --shadow-xs: 0 2px 8px  rgba(15,23,42,.06);
      --shadow-sm: 0 4px 16px rgba(15,23,42,.08);
      --shadow-md: 0 10px 28px rgba(15,23,42,.12);
      --shadow-lg: 0 24px 56px rgba(15,23,42,.18);
      --shadow-xl: 0 40px 80px rgba(15,23,42,.22);
      --radius-xl: 26px;
      --radius-lg: 20px;
      --radius-md: 14px;
      --radius-sm: 10px;
      --radius-pill: 999px;
      --ease: cubic-bezier(.4,0,.2,1);
      --ease-spring: cubic-bezier(.34,1.56,.64,1);
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation-duration:.01ms!important; transition-duration:.01ms!important; }
    }

    html { scroll-behavior: smooth; }

    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, system-ui, sans-serif;
      background:
        radial-gradient(ellipse 1400px 700px at 5% -5%,  rgba(212,175,55,.10) 0%, transparent 55%),
        radial-gradient(ellipse 1000px 600px at 90% 10%, rgba(198,226,216,.60) 0%, transparent 55%),
        linear-gradient(160deg, #f7fbfa 0%, #eef4f1 45%, #f9fbff 100%);
      min-height: 100vh;
      color: var(--text-dark);
      -webkit-font-smoothing: antialiased;
      padding: clamp(1.5rem,3vw,2.5rem) clamp(1rem,4vw,3rem);
    }

    .page, #main, .initial-content, .page__inner-wrap, .page__content, .archive {
      max-width: none !important;
      width: 100% !important;
    }

    *:focus-visible {
      outline: 3px solid rgba(74,140,115,.55);
      outline-offset: 3px;
      border-radius: var(--radius-sm);
    }

    .media-shell {
      max-width: var(--shell-max);
      margin: 0 auto;
      padding: 0 var(--shell-pad);
      position: relative;
    }

    .lang-toggle {
      position: absolute;
      top: .25rem; right: 1.75rem;
      display: inline-flex;
      gap: .45rem;
      z-index: 10;
    }
    .lang-btn {
      border: 1px solid rgba(15,23,42,.09);
      background: rgba(255,255,255,.88);
      color: var(--green-800);
      padding: .28rem .75rem;
      border-radius: var(--radius-pill);
      font-size: .72rem;
      font-weight: 700;
      letter-spacing: .09em;
      text-transform: uppercase;
      cursor: pointer;
      backdrop-filter: blur(10px);
      box-shadow: 0 3px 12px rgba(15,23,42,.07);
      transition: transform .2s var(--ease), background .2s var(--ease),
                  box-shadow .2s var(--ease), color .2s var(--ease),
                  border-color .2s var(--ease);
    }
    .lang-btn:hover  { background:#fff; transform:translateY(-1px); box-shadow:0 7px 20px rgba(15,23,42,.14); }
    .lang-btn.active { background:var(--green-800); color:#fff; border-color:var(--green-800); }

    .media-header {
      position: relative;
      margin: 1.75rem 0 3rem;
      border-radius: var(--radius-xl);
      overflow: hidden;
      background: var(--white);
      box-shadow: var(--shadow-md);
      border: 1px solid rgba(15,23,42,.055);
      display: flex;
      align-items: stretch;
    }

    .media-header::before {
      content: '';
      position: absolute;
      left: 0; top: 0; bottom: 0;
      width: 5px;
      background: linear-gradient(180deg, var(--gold) 0%, rgba(212,175,55,.3) 100%);
      border-radius: var(--radius-xl) 0 0 var(--radius-xl);
    }

    .media-header::after {
      content: '';
      position: absolute;
      inset: 0;
      background:
        radial-gradient(ellipse 600px 300px at -5% 0%, rgba(212,175,55,.13) 0%, transparent 60%),
        radial-gradient(ellipse 500px 300px at 110% 100%, rgba(198,226,216,.5) 0%, transparent 60%);
      pointer-events: none;
    }

    .media-header-logo {
      flex: 0 0 auto;
      display: flex;
      align-items: center;
      padding: 2.2rem 2rem 2.2rem 2.8rem;
      position: relative;
      z-index: 1;
    }

    .media-header-divider {
      width: 1px;
      background: linear-gradient(180deg, transparent, rgba(15,23,42,.08), transparent);
      margin: 2rem 0;
      flex-shrink: 0;
    }

    .media-header-body {
      flex: 1;
      padding: 2.2rem 2.8rem 2.2rem 2.4rem;
      position: relative;
      z-index: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }

    .media-eyebrow {
      display: inline-flex;
      align-items: center;
      gap: .5rem;
      margin-bottom: .65rem;
    }
    .media-eyebrow-dot {
      width: 7px; height: 7px;
      border-radius: 50%;
      background: var(--gold);
      box-shadow: 0 0 0 3px rgba(212,175,55,.2);
    }
    .media-eyebrow-text {
      font-size: .7rem;
      font-weight: 800;
      letter-spacing: .2em;
      text-transform: uppercase;
      color: var(--green-700);
    }

    #media-title {
      font-size: clamp(1.8rem, 3vw, 2.5rem);
      font-weight: 900;
      color: var(--green-900);
      letter-spacing: -.035em;
      line-height: 1.15;
      margin-bottom: .5rem;
    }

    .media-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
      gap: clamp(1.2rem, 2vw, 1.8rem);
      margin-bottom: 3rem;
      --stagger: 60ms;
    }

    .media-card {
      background: var(--white);
      border-radius: var(--radius-lg);
      border: 1px solid var(--card-line);
      box-shadow: var(--card-shadow);
      overflow: hidden;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      position: relative;
      text-decoration: none;
      color: inherit;
      transition: transform .28s var(--ease), box-shadow .28s var(--ease), border-color .28s var(--ease);
      animation: cardIn .55s var(--ease) both;
    }
    .media-card:nth-child(1) { animation-delay: calc(1 * var(--stagger)); }
    .media-card:nth-child(2) { animation-delay: calc(2 * var(--stagger)); }
    .media-card:nth-child(3) { animation-delay: calc(3 * var(--stagger)); }
    .media-card:nth-child(4) { animation-delay: calc(4 * var(--stagger)); }
    .media-card:nth-child(5) { animation-delay: calc(5 * var(--stagger)); }
    .media-card:nth-child(6) { animation-delay: calc(6 * var(--stagger)); }
    .media-card:nth-child(7) { animation-delay: calc(7 * var(--stagger)); }
    .media-card:nth-child(8) { animation-delay: calc(8 * var(--stagger)); }

    @keyframes cardIn {
      from { opacity:0; transform:translateY(18px); }
      to   { opacity:1; transform:translateY(0); }
    }

    .media-card:hover {
      transform: translateY(-5px);
      box-shadow: var(--card-shadow-hover);
      border-color: rgba(30,64,52,.34);
    }
    /* the theme underlines every link in .archive, hover included */
    .archive a.media-card, .archive a.media-card:hover, .archive a.media-card:focus { text-decoration: none; }
    /* a small gold tick under the picture; it runs the full width on hover and keyboard focus */
    .media-card-inner { position: relative; }
    .media-card-inner::before { content: ''; position: absolute; left: 0; top: 0; height: 3px; width: var(--tick); background: var(--gold); transition: width .35s var(--ease); }
    .media-card:hover .media-card-inner::before, .media-card:focus-visible .media-card-inner::before { width: 100%; }
    .media-card:hover .card-img { transform: scale(1.05); }

    /* ── image area ── */
    .card-img-wrap {
      width: 100%;
      height: 176px;
      overflow: hidden;
      background: linear-gradient(135deg, #1e4034 0%, #2d5f4d 100%);
      flex-shrink: 0;
      position: relative;
    }

    .card-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform .3s var(--ease);
    }

    /* Square artwork (BBC Newshour): show all of it, never crop the logo */
    .card-img-wrap.card-img-wrap--square { background: #0b1c16; }
    .card-img-wrap--square .card-img { object-fit: contain; }
    /* The outlet's own small logo instead of a photo (VICE, TV Azteca): never stretched */
    .card-img-wrap--logo .card-img { object-fit: scale-down; padding: 0 12px; }
    /* outlet-initial fallback shown when no image loads */
    .card-img-fallback {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: .4rem;
      pointer-events: none;
    }
    .card-img-fallback-initial {
      width: 60px; height: 60px;
      border-radius: 14px;
      background: rgba(255,255,255,.08);
      border: 1px solid rgba(255,255,255,.28);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.25rem;
      font-weight: 900;
      color: #fff;
      letter-spacing: -.02em;
    }

    /* hide fallback once real image loads */
    .card-img-wrap.has-image .card-img-fallback { display: none; }
    /* shimmer while loading */
    .card-img-wrap.loading {
      background: linear-gradient(90deg, #1e4034 0%, #2d5f4d 50%, #1e4034 100%);
      background-size: 200% 100%;
      animation: shimmer 1.4s infinite;
    }
    @keyframes shimmer {
      0%   { background-position: 200% 0; }
      100% { background-position: -200% 0; }
    }

    .media-card-inner {
      padding: 1.4rem 1.5rem;
      display: flex;
      flex-direction: column;
      flex: 1;
      gap: .4rem;
    }

    .media-outlet {
      font-size: .68rem;
      text-transform: uppercase;
      letter-spacing: .14em;
      font-weight: 800;
      color: var(--green-800);
      display: inline-flex;
      align-items: center;
      gap: .35rem;
      width: fit-content;
    }
    .media-outlet::before { flex: none;
      content: '';
      width: 5px; height: 5px;
      border-radius: 50%;
      background: var(--green-700);
      opacity: .8;
    }

    .media-title {
      font-size: 1.06rem;
      font-weight: 800;
      color: var(--green-900);
      line-height: 1.4;
      letter-spacing: -.015em;
      flex: 1;
    }
    .media-card .media-title { margin: 0; }
    .media-foot {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: .5rem;
      padding-top: .9rem;
      border-top: 1px solid rgba(30,64,52,.14);
    }
    .media-arrow {
      width: 28px; height: 28px;
      flex-shrink: 0;
      border-radius: 50%;
      background: var(--green-50);
      border: 1px solid rgba(45,95,77,.2);
      display: flex;
      align-items: center;
      justify-content: center;
      transition: background .2s var(--ease), transform .2s var(--ease-spring);
    }
    .media-arrow svg { width: 13px; height: 13px; stroke: var(--green-700); fill: none; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; transition: stroke .2s; }
    .media-card:hover .media-arrow { background: var(--green-800); transform: translate(2px,-2px); }
    .media-card:hover .media-arrow--in { transform: translateX(3px); }
    .media-card:hover .media-arrow svg { stroke: #fff; }

    .media-tag {
      font-size: .72rem;
      text-transform: uppercase;
      letter-spacing: .1em;
      font-weight: 750;
      padding: .2rem .65rem;
      border-radius: var(--radius-pill);
      display: inline-flex;
      width: fit-content;
      background: #e3efe8;
      color: var(--green-800);
      border: 1px solid #bfd6ca;
    }

    @media (max-width: 900px) {
      body { padding: 1.4rem 1rem; }
      .media-shell { margin-left: 0; }
      .lang-toggle { position: static; margin-bottom: .75rem; }
      .media-header { flex-direction: column; }
      .media-header-logo { padding: 1.6rem 1.6rem 0; }
      .media-header-divider { display: none; }
      .media-header-body { padding: 1rem 1.6rem 1.8rem; }
      #media-title { font-size: 1.65rem; }
      .media-grid { grid-template-columns: 1fr; }
    }
    @media (max-width: 480px) {
      .media-card-inner { padding: 1.1rem 1.1rem 1.3rem; }
      .card-img-wrap { height: 120px; }
    }
    /* Tablets: two columns, not one very wide one */
    @media (min-width: 601px) and (max-width: 900px) {
      .media-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    /* Phones: each card is one compact row, thumbnail left and text right */
    @media (max-width: 600px) {
      .media-grid { gap: .7rem; margin-bottom: 1.5rem; }
      .media-card { flex-direction: row; align-items: stretch; border-radius: 16px; }
      .media-card:hover { transform: none; }
      .media-card .card-img-wrap { flex: 0 0 104px; width: 104px; height: auto; min-height: 104px; }
      .media-card .card-img { position: absolute; inset: 0; }
      .card-img-fallback-initial { width: 44px; height: 44px; font-size: 1rem; }
      .media-card .media-card-inner { padding: .8rem .95rem .85rem; gap: .32rem; min-width: 0; justify-content: center; }
      .media-outlet { font-size: .62rem; letter-spacing: .12em; }
      .media-card .media-title { margin: 0; flex: 0 1 auto; font-size: .98rem; line-height: 1.35; overflow-wrap: anywhere; }
      /* picture on the left here, so the tick runs down its edge */
      .media-card .media-card-inner::before { width: 3px; height: var(--tick); }
      .media-foot { margin-top: .3rem; padding-top: 0; border-top: 0; }
      .media-arrow { display: none; }
      .media-card .media-tag { font-size: .62rem; padding: .1rem .55rem; }
    }
  </style>
</head>
<body>
  <div class="media-shell">


    <header class="media-header">
      <div class="lang-toggle" aria-label="Language selection">
        <button type="button" class="lang-btn active" data-lang="en">EN</button>
        <button type="button" class="lang-btn" data-lang="es">ES</button>
      </div>

      <div class="media-header-logo">
        <img class="found-logo-tile" src="/images/logo_FOUND_leaf.png" alt="FOUND">
      </div>
      <div class="media-header-divider"></div>
      <div class="media-header-body">
        <div class="media-eyebrow">
          <span class="media-eyebrow-dot"></span>
          <span class="media-eyebrow-text fx">FOUND<span class="fxb">{</span><span id="media-pill">Media · Coverage</span><span class="fxb">}</span></span>
        </div>
        <h1 id="media-title">Media Coverage</h1>
      </div>
    </header>

    <section class="media-grid">

      <a class="media-card" href="/news/#bbc-newshour-2026">
        <div class="card-img-wrap has-image card-img-wrap--square">
          <img class="card-img" src="/images/bbc_newshour_2026_thumb.jpg" alt="BBC Newshour, BBC World Service" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">BBC World Service</div>
          <h3 class="media-title">Newshour: The Story of the Missing, an AI-assisted finding and technology built with searching families</h3>
          <div class="media-foot"><span class="media-tag" data-key="radio">Radio interview</span><span class="media-arrow media-arrow--in" aria-hidden="true"><svg viewBox="0 0 24 24"><polyline points="9 18 15 12 9 6"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="/news/#books-volumes-2-3-2026">
        <div class="card-img-wrap has-image">
          <img class="card-img" src="/images/media-thumb-books-fil.jpg" alt="The panel presenting volumes 2 and 3 at the Guadalajara International Book Fair, with photographs of missing people on the table" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Crónica · Meridiano · Jalisco&nbsp;TV · Tercera&nbsp;Vía</div>
          <h3 class="media-title" id="media-books-title">FOUND book, Volumes 2 and 3, presented at the Guadalajara International Book Fair (FIL)</h3>
          <div class="media-foot"><span class="media-tag" data-key="press">Press coverage</span><span class="media-arrow media-arrow--in" aria-hidden="true"><svg viewBox="0 0 24 24"><polyline points="9 18 15 12 9 6"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://editorial.centrogeo.edu.mx/libros/news/3/" target="_blank" rel="noopener">
        <div class="card-img-wrap has-image card-img-wrap--square">
          <img class="card-img" src="/images/media-thumb-books-covers.jpg" alt="Covers of volumes 2 and 3 of Interpretar la naturaleza para encontrar a quienes nos faltan" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">CentroGeo</div>
          <h3 class="media-title" id="media-centrogeo-title">Volumes 2 and 3, co-published by the Government of Jalisco and CentroGeo, presented at the FIL Guadalajara</h3>
          <div class="media-foot"><span class="media-tag" data-key="announcement">Announcement</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.museocasadelamemoria.gov.co/noticias/encontrar-a-las-personas-que-nos-hacen-falta-mision-de-alianza-entre-medellin-reino-unido-y-mexico/" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.museocasadelamemoria.gov.co/noticias/encontrar-a-las-personas-que-nos-hacen-falta-mision-de-alianza-entre-medellin-reino-unido-y-mexico/">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">MM</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Museo Medellín</div>
          <h3 class="media-title">Encontrar a las personas que nos hacen falta: misión de alianza entre Medellín, Reino Unido y México</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.theguardian.com/global-development/2025/nov/19/dead-pigs-grieving-mothers-missing-people-mexico-mexican-cartel-victims" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.theguardian.com/global-development/2025/nov/19/dead-pigs-grieving-mothers-missing-people-mexico-mexican-cartel-victims">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">GU</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">The Guardian</div>
          <h3 class="media-title">How dead pigs are helping in the search for missing victims of Mexico's drug wars</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.bbc.com/mundo/articles/c4gv9r1120mo" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.bbc.com/mundo/articles/c4gv9r1120mo">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">BB</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">BBC Mundo</div>
          <h3 class="media-title">Los cerdos y los insectos que están ayudando a encontrar a los desaparecidos en México</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://apnews.com/article/mexico-cartels-disappeared-technology-pigs-9e0fec063c7365c9b1dc4d2262313f86" target="_blank" rel="noopener">
        <div class="card-img-wrap has-image" data-url="https://apnews.com/article/mexico-cartels-disappeared-technology-pigs-9e0fec063c7365c9b1dc4d2262313f86">
          <img class="card-img" src="/images/media-thumb-ap-pigs.jpg" alt="A drone controller showing thermal and aerial views of pigs at an experimental site" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Associated Press</div>
          <h3 class="media-title">Why are scientists dressing pigs in clothes and burying them in Mexico?</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://apnews.com/article/mexico-desaparecidos-busqueda-ciencia-tecnologia-dron-92f74132a9a5035b73795181a1023d1e" target="_blank" rel="noopener">
        <div class="card-img-wrap has-image" data-url="https://apnews.com/article/mexico-desaparecidos-busqueda-ciencia-tecnologia-dron-92f74132a9a5035b73795181a1023d1e">
          <img class="card-img" src="/images/media-thumb-ap-drone-fog.jpg" alt="Survey drone flying low over a field site in the fog" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Associated Press</div>
          <h3 class="media-title">Ciencia, tecnología y cerdos. México experimenta nuevas formas de buscar a los desaparecidos</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Artículo</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.independent.co.uk/news/world/americas/mexico-pigs-tools-drug-cartel-b2797915.html" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.independent.co.uk/news/world/americas/mexico-pigs-tools-drug-cartel-b2797915.html">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">IN</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">The Independent</div>
          <h3 class="media-title">How pigs could help find missing Mexican drug cartel victims</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.vice.com/en/article/mexico-is-using-pigs-drones-and-lasers-to-find-drug-cartel-victims/" target="_blank" rel="noopener">
        <div class="card-img-wrap card-img-wrap--logo" data-url="https://www.vice.com/en/article/mexico-is-using-pigs-drones-and-lasers-to-find-drug-cartel-victims/">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">VC</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">VICE</div>
          <h3 class="media-title">Mexico Is Using Pigs, Drones, and Lasers to Find Drug Cartel Victims</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.latimes.com/science/story/2025-07-29/why-are-scientists-dressing-pigs-in-clothes-and-burying-them-in-mexico" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.latimes.com/science/story/2025-07-29/why-are-scientists-dressing-pigs-in-clothes-and-burying-them-in-mexico">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">LA</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Los Angeles Times</div>
          <h3 class="media-title">Why are scientists dressing pigs in clothes and burying them in Mexico?</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.nbcnews.com/news/amp/rcna221791" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.nbcnews.com/news/amp/rcna221791">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">NB</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">NBC News</div>
          <h3 class="media-title">Clothed pigs are buried in Mexico as scientists use them in search of missing</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.animalpolitico.com/sociedad/familias-desaparecidos-fosas-clandestinas-jalisco-tecnologia" target="_blank" rel="noopener">
        <div class="card-img-wrap has-image" data-url="https://www.animalpolitico.com/sociedad/familias-desaparecidos-fosas-clandestinas-jalisco-tecnologia">
          <img class="card-img" src="/images/media-thumb-ap-drones.jpg" alt="Spectral analysis of drone imagery over a search site" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Animal Político</div>
          <h3 class="media-title">Con tecnología y drones, investigadores y familias de desaparecidos encuentran fosas clandestinas en Jalisco</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Artículo</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.science.org/content/article/satellites-could-reveal-secret-burial-grounds-mexico-s-murder-victims" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.science.org/content/article/satellites-could-reveal-secret-burial-grounds-mexico-s-murder-victims">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">SC</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Science</div>
          <h3 class="media-title">Satellites could reveal the secret burial grounds of Mexico's murder victims</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://es.wired.com/articulos/tecnologia-geoespacial-expone-el-horror-de-las-fosas-clandestinas-en-mexico" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://es.wired.com/articulos/tecnologia-geoespacial-expone-el-horror-de-las-fosas-clandestinas-en-mexico">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">WI</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">WIRED</div>
          <h3 class="media-title">Cómo la tecnología geoespacial expone el horror de las fosas clandestinas en México</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Artículo</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://english.elpais.com/international/2025-03-28/mexicos-izaguirre-ranch-high-concentrations-of-ash-suggest-the-presence-of-clandestine-crematoriums.html" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://english.elpais.com/international/2025-03-28/mexicos-izaguirre-ranch-high-concentrations-of-ash-suggest-the-presence-of-clandestine-crematoriums.html">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">EP</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">El País</div>
          <h3 class="media-title">Mexico's Izaguirre ranch: high concentrations of ash suggest clandestine crematoriums</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://elpais.com/mexico/2025-03-28/altas-concentraciones-de-ceniza-y-humo-de-gasolina-los-indicios-que-apuntan-a-que-en-el-rancho-de-teuchitlan-hubo-crematorios-clandestinos.html" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://elpais.com/mexico/2025-03-28/altas-concentraciones-de-ceniza-y-humo-de-gasolina-los-indicios-que-apuntan-a-que-en-el-rancho-de-teuchitlan-hubo-crematorios-clandestinos.html">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">EP</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">El País</div>
          <h3 class="media-title">Altas concentraciones de ceniza y humo: indicios de crematorios clandestinos en Teuchitlán</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Artículo</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.tvazteca.com/aztecanoticias/tecnologia-drones-desapariciones-mexico-fosas-clandestinas" target="_blank" rel="noopener">
        <div class="card-img-wrap card-img-wrap--logo" data-url="https://www.tvazteca.com/aztecanoticias/tecnologia-drones-desapariciones-mexico-fosas-clandestinas">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">TV</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">TV Azteca</div>
          <h3 class="media-title">Tecnología contra las desapariciones en México</h3>
          <div class="media-foot"><span class="media-tag" data-key="tv">TV Segment</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://animalpolitico.com/analisis/invitades/libro-madres-buscadoras-fil" target="_blank" rel="noopener">
        <div class="card-img-wrap has-image" data-url="https://animalpolitico.com/analisis/invitades/libro-madres-buscadoras-fil">
          <img class="card-img" src="/images/media-thumb-ap-libro.jpg" alt="The FOUND book &quot;Interpretar la naturaleza para encontrar a quienes nos faltan&quot;" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Animal Político</div>
          <h3 class="media-title">Interpretar la naturaleza para encontrar a quienes nos faltan</h3>
          <div class="media-foot"><span class="media-tag" data-key="opinion">Opinion</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.reuters.com/world/americas/mexico-mothers-missing-turn-drones-look-unmarked-graves-2024-01-26/" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.reuters.com/world/americas/mexico-mothers-missing-turn-drones-look-unmarked-graves-2024-01-26/">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">RE</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">Reuters</div>
          <h3 class="media-title">In Mexico, mothers of the missing turn to drones to look for unmarked graves</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Article</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://twitter.com/cgtnamerica/status/1751362286118150555" target="_blank" rel="noopener">
        <div class="card-img-wrap has-image" data-url="https://twitter.com/cgtnamerica/status/1751362286118150555">
          <img class="card-img" src="/images/media-thumb-cgtn.jpg" alt="Searching mothers digging with shovels at a site in Jalisco" loading="lazy">
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">CGTN America</div>
          <h3 class="media-title">Jalisco mothers search for hidden graves with drones</h3>
          <div class="media-foot"><span class="media-tag" data-key="tv-social">TV / Social</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

      <a class="media-card" href="https://www.sinembargo.mx/18-12-2023/4440515" target="_blank" rel="noopener">
        <div class="card-img-wrap" data-url="https://www.sinembargo.mx/18-12-2023/4440515">
          <div class="card-img-fallback"><div class="card-img-fallback-initial">SE</div></div>
        </div>
        <div class="media-card-inner">
          <div class="media-outlet">SinEmbargo</div>
          <h3 class="media-title">Tecnología para hallarlos</h3>
          <div class="media-foot"><span class="media-tag" data-key="article">Artículo</span><span class="media-arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="8 7 17 7 17 16"/></svg></span></div>
        </div>
      </a>

    </section>

  </div>

  <script>
  (function(){

    /* ── translations ── */
    const translations = {
      en:{ 'media-pill':'Media · Coverage','media-title':'Media Coverage','media-centrogeo-title':'Volumes 2 and 3, co-published by the Government of Jalisco and CentroGeo, presented at the FIL Guadalajara','media-books-title':'FOUND book, Volumes 2 and 3, presented at the Guadalajara International Book Fair (FIL)' },
      es:{ 'media-pill':'Medios · Cobertura','media-title':'Cobertura en medios','media-centrogeo-title':'Los volúmenes 2 y 3, coeditados por el Gobierno de Jalisco y CentroGeo, presentados en la FIL Guadalajara','media-books-title':'Volúmenes 2 y 3 del libro de FOUND, presentados en la FIL Guadalajara' }
    };
    const tagLabels = {
      en:{ article:'Article', radio:'Radio interview', tv:'TV Segment', 'tv-social':'TV / Social', opinion:'Opinion', press:'Press coverage', announcement:'Announcement' },
      es:{ article:'Artículo', radio:'Entrevista de radio', tv:'Segmento TV', 'tv-social':'TV / Redes', opinion:'Opinión', press:'Cobertura de prensa', announcement:'Anuncio' }
    };

    /* ── verified OG image cache ──────────────────────────────────────────
       Only URLs that are real, publicly accessible CDN images go here.
       Fabricated / guessed paths have been removed — they silently 404ed.
       To add more: open the article, right-click the hero image → Copy image address.
    ────────────────────────────────────────────────────────────────────── */
  const imageCache = {
  /* NBC News – the old media4 address is a 404 */
  'https://www.nbcnews.com/news/amp/rcna221791':
    'https://media-cldnry.s-nbcnews.com/image/upload/t_fit-1000w,f_auto,q_auto:best/rockcms/2025-07/250729-Zapopan-ch-1409-5f806d.jpg',
  /* BBC Mundo – verified ichef.bbci.co.uk CDN */
  'https://www.bbc.com/mundo/articles/c4gv9r1120mo':
    'https://ichef.bbci.co.uk/ace/ws/960/cpsprodpb/b0cc/live/6dd78840-9ebb-11f0-85b6-27ff7e482819.jpg',
  /* El País (English & Spanish) – same image */
  'https://english.elpais.com/international/2025-03-28/mexicos-izaguirre-ranch-high-concentrations-of-ash-suggest-the-presence-of-clandestine-crematoriums.html':
    'https://imagenes.elpais.com/resizer/v2/5DABWFBL4VEBVBR5EIKKVFRESM.png?auth=9adc5210e779bc292717217b2f47e0aee59c66535e9f222f1070a21c00e54fbb&width=1200',
  'https://elpais.com/mexico/2025-03-28/altas-concentraciones-de-ceniza-y-humo-de-gasolina-los-indicios-que-apuntan-a-que-en-el-rancho-de-teuchitlan-hubo-crematorios-clandestinos.html':
    'https://imagenes.elpais.com/resizer/v2/5DABWFBL4VEBVBR5EIKKVFRESM.png?auth=9adc5210e779bc292717217b2f47e0aee59c66535e9f222f1070a21c00e54fbb&width=1200',
  /* Reuters – verified */
  'https://www.reuters.com/world/americas/mexico-mothers-missing-turn-drones-look-unmarked-graves-2024-01-26/':
    'https://www.reuters.com/resizer/v2/X6RTO532DRPT7JPBEEGLTE3DJY.jpg?auth=0317c4086f252f559ecf2bc523208bba7a2d81ec1308e0aae7e35826387c779f&width=960&quality=80',
  /* Museo Medellín – verified wp-content path */
  'https://www.museocasadelamemoria.gov.co/noticias/encontrar-a-las-personas-que-nos-hacen-falta-mision-de-alianza-entre-medellin-reino-unido-y-mexico/':
    'https://www.museocasadelamemoria.gov.co/wp-content/uploads/2026/02/5.jpeg',
  /* The Independent – verified static.independent.co.uk */
  'https://www.independent.co.uk/news/world/americas/mexico-pigs-tools-drug-cartel-b2797915.html':
    'https://static.independent.co.uk/2025/07/29/05/Mexico_Disappeared_Science_73653.jpg?width=1000&quality=75&auto=webp',
  /* The Guardian */
  'https://www.theguardian.com/global-development/2025/nov/19/dead-pigs-grieving-mothers-missing-people-mexico-mexican-cartel-victims':
    'https://i.guim.co.uk/img/media/a4f0273b6434132a9a64254814c782cf7ad4cc09/836_132_5157_3438/master/5157.jpg?width=1900&dpr=1&s=none&crop=none',
  /* Vice */
  'https://www.vice.com/en/article/mexico-is-using-pigs-drones-and-lasers-to-find-drug-cartel-victims/':
    'https://www.vice.com/wp-content/uploads/sites/2/2024/06/vice-logo_white@2x.png?resize=150,48',
  /* Los Angeles Times */
  'https://www.latimes.com/science/story/2025-07-29/why-are-scientists-dressing-pigs-in-clothes-and-burying-them-in-mexico':
    'https://ca-times.brightspotcdn.com/dims4/default/90e3690/2147483647/strip/true/crop/6000x4000+0+0/resize/1200x800!/format/webp/quality/75/?url=https%3A%2F%2Fcalifornia-times-brightspot.s3.amazonaws.com%2Fc8%2F73%2Fd34a1997355bc3ef47a5b6d7295f%2F73062f68829c4f328744e1d92862bfcb',
  /* NBC News */
  'https://www.nbcnews.com/news/latino/mexico-pigs-buried-help-find-missing-rcna221791':
    'https://media-cldnry.s-nbcnews.com/image/upload/t_fit-1000w,f_auto,q_auto:best/rockcms/2025-07/250729-Zapopan-ch-1409-5f806d.jpg',
  /* Animal Politico */
  'https://www.animalpolitico.com/sociedad/familias-desaparecidos-fosas-clandestinas-jalisco-tecnologia':
    'https://grupoanimal.mx/api/image-proxy?url=https%3A%2F%2Fap-cdn.sfo3.cdn.digitaloceanspaces.com%2Fuploads%2F2024%2F11%2Fmadres-buscadoras-ia.jpg',
  /* Science */
  'https://www.science.org/content/article/satellites-could-reveal-secret-burial-grounds-mexico-s-murder-victims':
    'https://www.science.org/do/10.1126/science.z3qry0t/full/_20250825_on_drug_war_graves.jpg',
  /* Wired */
  'https://es.wired.com/articulos/tecnologia-geoespacial-expone-el-horror-de-las-fosas-clandestinas-en-mexico':
    'https://media.es.wired.com/photos/6524b15390bca1e6dd148cb7/master/w_1600,c_limit/%20Familiares%20de%20vi%CC%81ctimas%20desaparecidas%20y%20miembros%20de%20la%20Comisio%CC%81n%20Nacional%20de%20Bu%CC%81squeda%20y%20Guardias%20Nacionales%20buscan%20personas%20desaparecidas%20en%20Morelos,%202022..jpg',
  /* TV Azteca */
  'https://www.tvazteca.com/aztecanoticias/tecnologia-drones-desapariciones-mexico-fosas-clandestinas':
    'https://tvazteca.brightspotcdn.com/dims4/default/1eaebde/2147483647/strip/true/crop/92x59+0+0/resize/70x45!/format/webp/quality/90/?url=http%3A%2F%2Ftv-azteca-brightspot.s3.amazonaws.com%2F26%2F7e%2F9c61ae1d4b8dbcc1c816c086707d%2Fimagotipo-azteca.webp',
  /* Animal Politico Interpretar la Naturaleza */
  'https://animalpolitico.com/analisis/invitades/libro-madres-buscadoras-fil':
    'https://grupoanimal.mx/api/image-proxy?url=https%3A%2F%2Fap-cdn.sfo3.cdn.digitaloceanspaces.com%2Fuploads%2F2024%2F11%2Fmadres-buscadoras-ia.jpg',
  /* CGTN America */
  'https://twitter.com/cgtnamerica/status/1751362286118150555':
    'https://pbs.twimg.com/media/GE4Wp0mWMAA29uD?format=jpg&name=small',
  /* SinEmbargo */
  'https://www.sinembargo.mx/18-12-2023/4440515':
    'https://www.sinembargo.mx/wp-content/uploads/2023/12/busqueda-fosas-2-768x768.jpeg'
};

    /* ── load image for one card ── */
    function loadCard(wrap) {
      const url = wrap.dataset.url;
      /* a card with its own picture keeps it: never stack a remote one on top */
      if (!url || wrap.classList.contains('has-image')) return;

      const cached = imageCache[url];
      if (cached) {
        tryImage(wrap, cached);
        return;
      }

      /* OG fetch fallback via allorigins proxy */
      wrap.classList.add('loading');
      const proxy = 'https://api.allorigins.win/raw?url=';
      fetch(proxy + encodeURIComponent(url), { signal: AbortSignal.timeout(6000) })
        .then(r => r.text())
        .then(html => {
          const m =
            html.match(/<meta[^>]+property=["']og:image["'][^>]+content=["']([^"']+)["']/i) ||
            html.match(/<meta[^>]+content=["']([^"']+)["'][^>]+property=["']og:image["']/i);
          wrap.classList.remove('loading');
          if (m && m[1]) tryImage(wrap, m[1]);
        })
        .catch(() => wrap.classList.remove('loading'));
    }

    /* try loading an image URL; silently keep fallback if it errors */
    function tryImage(wrap, src) {
      const img = new Image();
      img.className = 'card-img';
      img.alt = '';
      img.onload = () => {
        wrap.classList.add('has-image');
        wrap.insertBefore(img, wrap.firstChild);
      };
      img.onerror = () => { /* fallback stays visible */ };
      img.src = src;
    }

    /* ── language ── */
    function setLanguage(lang) {
      const dict = translations[lang] || translations.en;
      Object.keys(dict).forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerHTML = dict[id];
      });
      const tagMap = tagLabels[lang] || tagLabels.en;
      document.querySelectorAll('.media-tag').forEach(el => {
        const key = el.dataset.key;
        if (key && tagMap[key]) el.textContent = tagMap[key];
      });
      document.documentElement.lang = lang === 'es' ? 'es' : 'en';
      document.querySelectorAll('.lang-btn').forEach(btn =>
        btn.classList.toggle('active', btn.dataset.lang === lang)
      );
      try { localStorage.setItem('found-lang', lang); } catch(e) {}
    }

    /* ── init ── */
    document.addEventListener('DOMContentLoaded', function() {
      let saved = null;
      try { saved = localStorage.getItem('found-lang') || localStorage.getItem('found-lang-media'); } catch(e) {}
      setLanguage((saved === 'es' || saved === 'en') ? saved : 'en');

      document.querySelectorAll('.lang-btn').forEach(btn =>
        btn.addEventListener('click', () => setLanguage(btn.dataset.lang))
      );

      /* staggered load so network isn't hammered at once */
      document.querySelectorAll('.card-img-wrap').forEach((wrap, i) =>
        setTimeout(() => loadCard(wrap), i * 120)
      );
    });

  })();
  </script>
</body>
</html>
