---
layout: archive
title: "News"
permalink: /news/
author_profile: false
---
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FOUND — News & Updates</title>
  <!-- ═══════════════════════════════════════════════════════
       OPEN GRAPH — dynamic per-card when shared via #card-id
       ═══════════════════════════════════════════════════════ -->
  <meta property="og:type"         content="article">
  <meta property="og:site_name"    content="FOUND Project">
  <meta property="og:title"        content="FOUND — News &amp; Updates" id="og-title">
  <meta property="og:description"  content="Latest developments on our work across Mexico, Colombia, and beyond." id="og-description">
  <meta property="og:image"        content="https://github.com/FOUND-project/found-project.github.io/blob/master/images/Found_logo.jpg?raw=true" id="og-image">
  <meta property="og:url"          content="https://found-project.org/news/" id="og-url">
  <meta name="twitter:card"        content="summary_large_image">
  <meta name="twitter:title"       content="FOUND — News &amp; Updates" id="tw-title">
  <meta name="twitter:description" content="Latest developments on our work across Mexico, Colombia, and beyond." id="tw-description">
  <meta name="twitter:image"       content="https://github.com/FOUND-project/found-project.github.io/blob/master/images/Found_logo.jpg?raw=true" id="tw-image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet">
  <style>
    /* ═══════════════════════════════════════════════════════
       RESET & DESIGN TOKENS
       ═══════════════════════════════════════════════════════ */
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
      *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
    }
    html { scroll-behavior: smooth; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, system-ui, sans-serif;
      background: radial-gradient(ellipse 1400px 700px at 5% -5%, rgba(212,175,55,.10) 0%, transparent 55%), radial-gradient(ellipse 1000px 600px at 90% 10%, rgba(198,226,216,.60) 0%, transparent 55%), linear-gradient(160deg, #f7fbfa 0%, #eef4f1 45%, #f9fbff 100%);
      min-height: 100vh;
      color: var(--text-dark);
      -webkit-font-smoothing: antialiased;
      padding: clamp(1.5rem,3vw,2.5rem) clamp(1rem,4vw,3rem);
    }
    .page, #main, .initial-content, .page__inner-wrap, .page__content, .archive { max-width: none !important; width: 100% !important; }
    *:focus-visible { outline: 3px solid rgba(74,140,115,.55); outline-offset: 3px; border-radius: var(--radius-sm); }
    .news-shell { max-width: var(--shell-max); margin: 0 auto; padding: 0 var(--shell-pad); position: relative; }
    .lang-toggle { position: absolute; top: .25rem; right: 1.75rem; display: inline-flex; gap: .45rem; z-index: 10; }
    .lang-btn { border: 1px solid rgba(15,23,42,.09); background: rgba(255,255,255,.88); color: var(--green-800); padding: .28rem .75rem; border-radius: var(--radius-pill); font-size: .72rem; font-weight: 700; letter-spacing: .09em; text-transform: uppercase; cursor: pointer; backdrop-filter: blur(10px); box-shadow: 0 3px 12px rgba(15,23,42,.07); transition: transform .2s var(--ease), background .2s var(--ease), box-shadow .2s var(--ease), color .2s var(--ease), border-color .2s var(--ease); }
    .lang-btn:hover { background:#fff; transform:translateY(-1px); box-shadow:0 7px 20px rgba(15,23,42,.14); }
    .lang-btn.active { background:var(--green-800); color:#fff; border-color:var(--green-800); }
    .news-header { position: relative; margin: 1.75rem 0 3rem; border-radius: var(--radius-xl); overflow: hidden; background: var(--white); box-shadow: var(--shadow-md); border: 1px solid rgba(15,23,42,.055); display: flex; align-items: stretch; }
    .news-header::before { content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 5px; background: linear-gradient(180deg, var(--gold) 0%, rgba(212,175,55,.3) 100%); border-radius: var(--radius-xl) 0 0 var(--radius-xl); }
    .news-header::after { content: ''; position: absolute; inset: 0; background: radial-gradient(ellipse 600px 300px at -5% 0%, rgba(212,175,55,.13) 0%, transparent 60%), radial-gradient(ellipse 500px 300px at 110% 100%, rgba(198,226,216,.5) 0%, transparent 60%); pointer-events: none; }
    .news-header-logo { flex: 0 0 auto; display: flex; align-items: center; padding: 2.2rem 2rem 2.2rem 2.8rem; position: relative; z-index: 1; }
    .news-header-divider { width: 1px; background: linear-gradient(180deg, transparent, rgba(15,23,42,.08), transparent); margin: 2rem 0; flex-shrink: 0; }
    .news-header-body { flex: 1; padding: 2.2rem 2.8rem 2.2rem 2.4rem; position: relative; z-index: 1; display: flex; flex-direction: column; justify-content: center; }
    .news-eyebrow { display: inline-flex; align-items: center; gap: .5rem; margin-bottom: .65rem; }
    .news-eyebrow-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--gold); box-shadow: 0 0 0 3px rgba(212,175,55,.2); }
    .news-eyebrow-text { font-size: .7rem; font-weight: 800; letter-spacing: .2em; text-transform: uppercase; color: var(--green-700); }
    #news-title { font-size: clamp(1.8rem, 3vw, 2.5rem); font-weight: 900; color: var(--green-900); letter-spacing: -.035em; line-height: 1.15; margin-bottom: .5rem; }
    #news-subtitle { font-size: clamp(.95rem, 1.3vw, 1.1rem); color: var(--text-medium); line-height: 1.75; max-width: 680px; }
    .news-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: clamp(1.2rem, 2vw, 1.8rem); margin-bottom: 2rem; --stagger: 60ms; }
    .news-card { background: var(--white); border-radius: var(--radius-lg); border: 1px solid var(--card-line); box-shadow: var(--card-shadow); overflow: hidden; cursor: pointer; display: flex; flex-direction: column; position: relative; transition: transform .28s var(--ease), box-shadow .28s var(--ease), border-color .28s var(--ease); animation: cardIn .55s var(--ease) both; }
    .news-card:nth-child(1) { animation-delay: calc(1 * var(--stagger)); }
    .news-card:nth-child(2) { animation-delay: calc(2 * var(--stagger)); }
    .news-card:nth-child(3) { animation-delay: calc(3 * var(--stagger)); }
    .news-card:nth-child(4) { animation-delay: calc(4 * var(--stagger)); }
    .news-card:nth-child(5) { animation-delay: calc(5 * var(--stagger)); }
    .news-card:nth-child(6) { animation-delay: calc(6 * var(--stagger)); }
    @keyframes cardIn { from { opacity:0; transform:translateY(18px); } to { opacity:1; transform:translateY(0); } }
    .news-card:hover { transform: translateY(-5px); box-shadow: var(--card-shadow-hover); border-color: rgba(30,64,52,.34); }
    /* a small gold tick under the picture; it runs the full width on hover and keyboard focus */
    .news-card .card-body { position: relative; }
    .news-card .card-body::before { content: ''; position: absolute; left: 0; top: 0; height: 3px; width: var(--tick); background: var(--gold); transition: width .35s var(--ease); }
    .news-card:hover .card-body::before, .news-card:focus-visible .card-body::before { width: 100%; }
    .card-banner { width: 100%; height: 176px; position: relative; overflow: hidden; flex-shrink: 0; }
    .card-banner img, .card-banner video { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .55s var(--ease); }
    .news-card:hover .card-banner img, .news-card:hover .card-banner video { transform: scale(1.05); }
    .card-banner.no-photo { background: var(--banner-bg, linear-gradient(135deg, #1e4034 0%, #2d5f4d 100%)); display: flex; align-items: center; justify-content: center; }
    .card-banner-icon { width: 52px; height: 52px; opacity: .22; color: #fff; }
    .card-banner-icon svg { width: 100%; height: 100%; fill: currentColor; }
    .card-banner-watermark { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); display: flex; flex-direction: column; align-items: center; gap: .5rem; }
    .card-banner-logo { width: 48px; height: 48px; border-radius: 12px; object-fit: cover; opacity: .32; border: 2px solid rgba(255,255,255,.25); }
    .card-banner-label { font-size: .62rem; font-weight: 800; letter-spacing: .22em; text-transform: uppercase; color: rgba(255,255,255,.45); }
    .card-banner.logo-contain { background: var(--banner-bg, linear-gradient(135deg, #2e1065 0%, #4c1d95 60%, #6d28d9 100%)); }
    .card-banner.logo-contain img { object-fit: contain; padding: 1.4rem; }
    .news-card:hover .card-banner.logo-contain img { transform: scale(1.03); }
    .card-banner::after { content: ''; position: absolute; inset: 0; background: linear-gradient(to bottom, transparent 60%, rgba(10,24,18,.22) 100%); pointer-events: none; }
    .card-banner.logo-contain::after { display: none; }
    .card-banner img[src*="bbc_newshour_2026_card"], .modal-hero-img[src*="bbc_newshour_2026_card"] { object-position: 50% 0; }
    .card-body { padding: 1.3rem 1.4rem 1.5rem; display: flex; flex-direction: column; flex: 1; gap: .5rem; }
    .card-meta { display: flex; align-items: center; justify-content: space-between; gap: .35rem .5rem; flex-wrap: wrap; }
    .card-badge { display: inline-flex; align-items: center; gap: .3rem; padding: .16rem .6rem; border-radius: var(--radius-pill); font-size: .66rem; font-weight: 800; letter-spacing: .13em; text-transform: uppercase; background: var(--badge-bg, rgba(30,64,52,.07)); color: var(--badge-color, var(--green-800)); border: 1px solid var(--badge-border, rgba(30,64,52,.16)); }
    .card-badge::before { content: ''; width: 5px; height: 5px; border-radius: 50%; background: currentColor; opacity: .7; }
    .card-date { font-size: .72rem; font-weight: 600; color: #4b5b54; letter-spacing: .03em; white-space: nowrap; }
    .card-title { font-size: 1.06rem; font-weight: 800; color: var(--green-900); line-height: 1.42; letter-spacing: -.015em; flex: 1; }
    .card-cta { display: flex; align-items: center; justify-content: space-between; margin-top: .4rem; padding-top: .9rem; border-top: 1px solid rgba(30,64,52,.14); }
    .card-read-more { font-size: .76rem; font-weight: 700; color: var(--green-700); letter-spacing: .04em; }
    .card-arrow { width: 28px; height: 28px; border-radius: 50%; background: var(--green-50); border: 1px solid rgba(45,95,77,.14); display: flex; align-items: center; justify-content: center; transition: background .2s var(--ease), transform .2s var(--ease-spring), box-shadow .2s var(--ease); flex-shrink: 0; }
    .card-arrow svg { width: 13px; height: 13px; stroke: var(--green-700); fill: none; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; transition: stroke .2s; }
    .news-card:hover .card-arrow { background: var(--green-800); transform: translateX(3px); box-shadow: 0 6px 16px rgba(30,64,52,.3); }
    .news-card:hover .card-arrow svg { stroke: #fff; }
    .modal-overlay { position: fixed; inset: 0; z-index: 9999; background: rgba(6,18,14,.62); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); display: flex; align-items: center; justify-content: center; padding: 1.5rem; opacity: 0; visibility: hidden; transition: opacity .32s var(--ease), visibility .32s var(--ease); }
    .modal-overlay.active { opacity: 1; visibility: visible; }
    .modal-panel { background: var(--white); border-radius: var(--radius-xl); max-width: 800px; width: 100%; max-height: 90vh; overflow-y: auto; overflow-x: hidden; box-shadow: var(--shadow-xl), 0 0 0 1px rgba(15,23,42,.06); transform: translateY(22px) scale(.965); transition: transform .35s var(--ease-spring); scrollbar-width: thin; scrollbar-color: var(--green-200) transparent; position: relative; }
    .modal-overlay.active .modal-panel { transform: translateY(0) scale(1); }
    .modal-panel::-webkit-scrollbar { width: 5px; }
    .modal-panel::-webkit-scrollbar-track { background: transparent; }
    .modal-panel::-webkit-scrollbar-thumb { background: var(--green-200); border-radius: 10px; }
    .modal-hero { position: relative; min-height: 200px; overflow: hidden; }
    .modal-hero-img { width: 100%; display: block; max-height: 340px; object-fit: cover; }
    .modal-hero.logo-contain { background: var(--hero-bg, linear-gradient(135deg, #2e1065 0%, #4c1d95 60%, #6d28d9 100%)); display: flex; align-items: center; justify-content: center; min-height: 240px; }
    .modal-hero.logo-contain .modal-hero-img { max-height: 220px; width: auto; max-width: 80%; object-fit: contain; padding: 1.5rem; }
    .modal-hero.logo-contain::after { display: none; }
    .modal-hero.full-image { background: #0b1c16; text-align: center; }
    .modal-hero.full-image .modal-hero-img { max-height: 80vh; width: auto; max-width: 100%; object-fit: contain; margin: 0 auto; }
    .modal-hero.full-image::after { display: none; }
.modal-hero.player .modal-player { display: block; margin: 0 auto; width: min(100%, 62vh); aspect-ratio: 1 / 1; background: #000; }
    .modal-hero.slides { background: #0b1c16; }
    .modal-hero.slides::after { display: none; }
    .modal-slides { display: flex; margin: 0 auto; width: min(100%, 64vh, 620px); overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior-x: contain; }
    .modal-slides::-webkit-scrollbar { display: none; }
    .modal-slides img { flex: 0 0 100%; width: 100%; aspect-ratio: 4 / 5; display: block; scroll-snap-align: start; scroll-snap-stop: always; }
    .slide-btn { position: absolute; top: 50%; z-index: 3; width: 42px; height: 42px; margin-top: -21px; padding: 0; border: 0; border-radius: 50%; background: rgba(255,255,255,.94); color: var(--green-900); box-shadow: 0 4px 16px rgba(15,23,42,.28); display: flex; align-items: center; justify-content: center; cursor: pointer; transition: opacity .2s; }
    .slide-btn svg { width: 18px; height: 18px; stroke: currentColor; fill: none; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
    .slide-btn.prev { left: 1rem; }
    .slide-btn.next { right: 1rem; }
    .slide-btn:disabled { opacity: 0; pointer-events: none; }
    @media (max-width: 700px) { .modal-hero.slides { padding-top: 58px; } .slide-btn { top: 10px; width: 38px; height: 38px; margin-top: 0; } .slide-btn.prev { left: 1rem; } .slide-btn.next { right: auto; left: calc(1rem + 48px); } .slide-btn:disabled { opacity: .35; } }
    .modal-hero-gradient { min-height: 160px; background: var(--hero-bg, linear-gradient(135deg, #1e4034 0%, #2d5f4d 60%, #4a8c73 100%)); display: flex; align-items: center; justify-content: center; position: relative; overflow: hidden; }
    .modal-hero-gradient::before { content: ''; position: absolute; inset: 0; background: radial-gradient(ellipse 80% 60% at 15% -10%, rgba(212,175,55,.22) 0%, transparent 60%), radial-gradient(ellipse 60% 80% at 90% 110%, rgba(255,255,255,.07) 0%, transparent 60%); }
    .modal-hero-wm { position: relative; z-index: 1; display: flex; flex-direction: column; align-items: center; gap: .65rem; }
    .modal-hero-logo { width: 56px; height: 56px; border-radius: 14px; object-fit: cover; opacity: .55; border: 2px solid rgba(255,255,255,.3); box-shadow: 0 8px 24px rgba(0,0,0,.25); }
    .modal-hero-news-label { font-size: .65rem; font-weight: 800; letter-spacing: .25em; text-transform: uppercase; color: rgba(255,255,255,.55); }
    .modal-hero::after { content: ''; position: absolute; inset: 0; background: linear-gradient(to bottom, transparent 30%, rgba(10,24,18,.5) 100%); pointer-events: none; }
    .modal-img-wm { position: absolute; bottom: 1.1rem; right: 1.2rem; z-index: 2; width: 38px; height: 38px; border-radius: 10px; object-fit: cover; opacity: .55; border: 2px solid rgba(255,255,255,.4); box-shadow: 0 4px 14px rgba(0,0,0,.3); }
    .modal-close { position: absolute; top: 1rem; right: 1rem; z-index: 10; width: 38px; height: 38px; border-radius: 50%; border: none; background: rgba(255,255,255,.9); backdrop-filter: blur(10px); box-shadow: 0 4px 16px rgba(15,23,42,.18); display: flex; align-items: center; justify-content: center; cursor: pointer; color: var(--green-800); transition: transform .2s var(--ease-spring), box-shadow .2s var(--ease), background .2s; }
    .modal-close:hover { transform: scale(1.1); box-shadow: 0 8px 24px rgba(15,23,42,.24); background: #fff; }
    .modal-close svg { width: 16px; height: 16px; stroke: currentColor; fill: none; stroke-width: 2.5; stroke-linecap: round; }
    .modal-content { padding: 2rem 2.5rem 1.6rem; }
    .modal-meta { display: flex; align-items: center; gap: .65rem; margin-bottom: .9rem; flex-wrap: wrap; }
    .modal-badge { display: inline-flex; align-items: center; gap: .3rem; padding: .18rem .65rem; border-radius: var(--radius-pill); font-size: .68rem; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; background: var(--badge-bg, rgba(30,64,52,.07)); color: var(--badge-color, var(--green-800)); border: 1px solid var(--badge-border, rgba(30,64,52,.16)); }
    .modal-badge::before { content: ''; width: 5px; height: 5px; border-radius: 50%; background: currentColor; opacity: .7; }
    .modal-date { font-size: .72rem; font-weight: 600; color: var(--text-light); }
    .modal-title { font-size: clamp(1.3rem, 2.4vw, 1.75rem); font-weight: 900; color: var(--green-900); line-height: 1.3; letter-spacing: -.025em; margin-bottom: 1.5rem; }
    .modal-divider { height: 1px; background: linear-gradient(90deg, var(--green-200), transparent); margin-bottom: 1.5rem; }
    .modal-body { color: var(--text-medium); line-height: 1.82; }
    .modal-body p { margin-bottom: 1rem; font-size: .97rem; }
    .modal-body strong { color: var(--green-900); font-weight: 700; }
    .modal-body em { font-style: italic; }
    .modal-body .video-embed { position: relative; aspect-ratio: 16/9; margin: 1.3rem 0 .55rem; border-radius: var(--radius-md); overflow: hidden; background: #000; box-shadow: var(--shadow-md); }
    .modal-body .video-embed iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
    .modal-body .video-caption { font-size: .9rem; line-height: 1.6; margin-bottom: 1.2rem; }
    .modal-body .ig-embed { display: flex; justify-content: center; margin: 1.3rem 0 1.2rem; }
    .modal-body .ig-embed .instagram-media, .modal-body .ig-embed iframe { margin: 0 auto !important; width: 100% !important; max-width: 540px !important; min-width: 0 !important; }
    .modal-body .ig-embed blockquote { border: 0; margin: 0 auto; padding: 0; font-style: normal; background: none; }
    .modal-body .ig-embed a.ig-fallback { display: block; padding: 1.1rem 1.2rem; border: 1px solid rgba(45,95,77,.2); border-radius: var(--radius-md); text-align: center; font-style: normal; text-decoration: none; }
    .modal-body a { color: var(--green-700); text-decoration: none; font-weight: 650; border-bottom: 2px solid rgba(45,95,77,.3); padding-bottom: .05rem; transition: border-color .2s, color .2s; }
    .modal-body a:hover { border-bottom-color: var(--gold); color: var(--green-700); }
    .modal-body ul { margin: .8rem 0 1.1rem 1.4rem; }
    .modal-body ul li { margin-bottom: .5rem; font-size: .97rem; }
    .modal-body img { width: 100%; border-radius: var(--radius-md); margin: 1.2rem 0 1rem; box-shadow: var(--shadow-md); }
    .modal-body .partner-logos { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 1rem 1.4rem; margin: 1.4rem 0 1.3rem; padding: 1.1rem 1.2rem; background: #fff; border: 1px solid rgba(30,64,52,.12); border-radius: var(--radius-md); }
    .modal-body .partner-logos img { width: auto; height: 46px; max-width: 46%; object-fit: contain; margin: 0; border-radius: 0; box-shadow: none; }
    .modal-body .partner-logos img.pl-tall { height: 62px; }
    .modal-body .partner-logos img.pl-wide { height: 32px; }
    .modal-body figure { margin: 1.2rem 0 1.1rem; }
    .modal-body figure img { margin: 0 0 .45rem; }
    .modal-body figcaption { font-family: inherit; font-size: .84rem; line-height: 1.5; color: #5b6b64; }
    .modal-body .fig-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .8rem; margin: 1.2rem 0 1.1rem; }
    .modal-body .fig-pair figure { margin: 0; }
    .modal-body figure.fig-tall { max-width: 360px; margin-left: auto; margin-right: auto; }
    .modal-body .fig-pair img { aspect-ratio: 3 / 4; object-fit: cover; }
    .modal-body .fig-pair.land img, .modal-body figure.fig-land img { aspect-ratio: 4 / 3; object-fit: cover; }
    @media (max-width: 480px) { .modal-body .fig-pair { grid-template-columns: minmax(0, 1fr); } }
    .modal-body a.register-btn { display: inline-flex; align-items: center; gap: .45rem; padding: .7rem 1.3rem; border-radius: 999px; background: var(--green-900); color: #fff; border: 0; font-weight: 750; letter-spacing: .02em; }
    .modal-body a.register-btn:hover { background: var(--green-700); color: #fff; }
    .modal-body .li-embed { display: flex; justify-content: center; margin: 1.4rem 0 1rem; }
    .modal-body .li-embed iframe { border-radius: var(--radius-md); box-shadow: var(--shadow-md); max-width: 100%; background: #fff; }
    .modal-footer { display: flex; align-items: center; gap: .65rem; padding: 1.1rem 2.5rem 1.6rem; border-top: 1px solid rgba(15,23,42,.055); }
    .modal-share-label { font-size: .68rem; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; color: var(--text-light); margin-right: .2rem; }
    .share-btn { width: 36px; height: 36px; border-radius: 50%; border: 1px solid rgba(15,23,42,.1); background: var(--green-50); color: var(--green-800); display: flex; align-items: center; justify-content: center; cursor: pointer; transition: transform .2s var(--ease-spring), box-shadow .2s var(--ease), background .2s, border-color .2s; }
    .share-btn:hover { transform: translateY(-2px); box-shadow: 0 6px 16px rgba(30,64,52,.2); background:#fff; }
    .share-btn svg { width: 15px; height: 15px; fill: currentColor; }
    .share-btn.copied { background: var(--green-800); color:#fff; border-color: var(--green-800); }
    .copy-tooltip { font-size: .7rem; font-weight: 700; color: var(--green-700); opacity: 0; transition: opacity .25s; margin-left: .1rem; }
    .copy-tooltip.show { opacity: 1; }
    .badge-award { --badge-bg: #f8f0d6; --badge-color:#6b5200; --badge-border:#e5d197; }
    .badge-media { --badge-bg: #1e4034; --badge-color:#fff; --badge-border:#1e4034; }
    .badge-field { --badge-bg: #e3efe8; --badge-color:#1e4034; --badge-border:#bfd6ca; }
    .badge-funding { --badge-bg: #f8f0d6; --badge-color:#6b5200; --badge-border:#e5d197; }
    .badge-coverage { --badge-bg: #1e4034; --badge-color:#fff; --badge-border:#1e4034; }
    .banner-award { --banner-bg: linear-gradient(135deg, #3d2a00 0%, #6b4c00 60%, #8a6d00 100%); }
    .banner-media { --banner-bg: linear-gradient(135deg, #0f1f40 0%, #1e3a8a 60%, #2563eb 100%); }
    .banner-field { --banner-bg: linear-gradient(135deg, #052e16 0%, #14532d 60%, #166534 100%); }
    .banner-funding { --banner-bg: linear-gradient(135deg, #2e1065 0%, #4c1d95 60%, #6d28d9 100%); }
    .banner-coverage { --banner-bg: linear-gradient(135deg, #450a0a 0%, #7f1d1d 60%, #b91c1c 100%); }
    @media (max-width: 900px) {
      body { padding: 1.4rem 1rem; }
      .news-shell { margin-left: 0; }
      .lang-toggle { position: static; margin-bottom: .75rem; }
      .news-header { flex-direction: column; }
      .news-header-logo { padding: 1.6rem 1.6rem 0; }
      .news-header-divider { display: none; }
      .news-header-body { padding: 1rem 1.6rem 1.8rem; }
      #news-title { font-size: 1.65rem; }
      .news-grid { grid-template-columns: 1fr; }
      .modal-content { padding: 1.5rem 1.4rem 1.2rem; }
      .modal-footer { padding: .9rem 1.4rem 1.3rem; }
    }
    @media (max-width: 480px) {
      .news-card .card-body { padding: 1.1rem 1.1rem 1.3rem; }
      .modal-panel { border-radius: var(--radius-lg); }
    }
    /* Tablets: two columns, not one very wide one */
    @media (min-width: 601px) and (max-width: 900px) {
      .news-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    /* The masthead sits above the overlay: keep the pop-up and its close button below it */
    @media (min-width: 601px) {
      .modal-overlay { padding-top: calc(70px + 1.25rem); padding-bottom: 1.25rem; }
      .modal-panel { max-height: calc(100vh - 70px - 2.5rem); max-height: calc(100dvh - 70px - 2.5rem); }
    }
    /* Phones: the pop-up starts below the fixed 70px masthead, so its close button is never covered */
    @media (max-width: 600px) {
      .news-grid { gap: 1rem; margin-bottom: 1.25rem; }
      .news-card:hover { transform: none; }
      .modal-overlay { align-items: flex-start; padding: calc(70px + .6rem) .6rem .6rem; }
      .modal-panel { max-height: calc(100vh - 70px - 1.2rem); max-height: calc(100dvh - 70px - 1.2rem); }
      .modal-content { padding: 1.25rem 1.15rem 1.1rem; }
      .modal-title { margin-bottom: 1.1rem; }
      .modal-divider { margin-bottom: 1.1rem; }
      .modal-footer { padding: .85rem 1.15rem 1.1rem; }
      .modal-body .partner-logos { gap: .8rem 1rem; padding: .9rem; }
    }
  </style>
</head>
<body>
  <div class="news-shell">
        <header class="news-header">
      <div class="lang-toggle" aria-label="Language selection">
        <button type="button" class="lang-btn active" data-lang="en">EN</button>
        <button type="button" class="lang-btn" data-lang="es">ES</button>
      </div>

      <div class="news-header-logo">
        <img class="found-logo-tile" src="/images/logo_FOUND_leaf.png" alt="FOUND">
      </div>
      <div class="news-header-divider"></div>
      <div class="news-header-body">
        <div class="news-eyebrow">
          <span class="news-eyebrow-dot"></span>
          <span class="news-eyebrow-text fx">FOUND<span class="fxb">{</span><span id="news-pill">News · Impact · Media</span><span class="fxb">}</span></span>
        </div>
        <h1 id="news-title">FOUND — News &amp; Updates</h1>
      </div>
    </header>
    <section class="news-grid" id="news-grid" aria-label="News articles"></section>
  </div>
  <div class="modal-overlay" id="modal-overlay" role="dialog" aria-modal="true" aria-labelledby="modal-title-el">
    <div class="modal-panel" id="modal-panel">
      <button class="modal-close" id="modal-close" aria-label="Close">
        <svg viewBox="0 0 24 24"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
      <div class="modal-hero" id="modal-hero"></div>
      <div class="modal-content">
        <div class="modal-meta">
          <span class="modal-badge" id="modal-badge"></span>
          <span class="modal-date" id="modal-date"></span>
        </div>
        <h2 class="modal-title" id="modal-title-el"></h2>
        <div class="modal-divider"></div>
        <div class="modal-body" id="modal-body"></div>
      </div>
      <div class="modal-footer">
        <span class="modal-share-label" id="share-label">Share</span>
        <button class="share-btn" id="btn-copy" title="Copy link">
          <svg viewBox="0 0 24 24"><path d="M16 1H4c-1.1 0-2 .9-2 2v14h2V3h12V1zm3 4H8c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h11c1.1 0 2-.9 2-2V7c0-1.1-.9-2-2-2zm0 16H8V7h11v14z"/></svg>
        </button>
        <span class="copy-tooltip" id="copy-tooltip">Copied!</span>
      </div>
    </div>
  </div>
  <script>
    (function(){
      'use strict';
      var LOGO = 'https://github.com/FOUND-project/found-project.github.io/blob/master/images/Found_logo.jpg?raw=true';
      var BASE_URL = 'https://found-project.org/news/';
      var newsCards = [
{
  id: 'bbc-newshour-2026',
  date: '2026-12-13',
  image: '/images/bbc_newshour_2026_card.jpg',
  player: '/images/bbc_newshour_2026.mp4',
  playerPoster: '/images/bbc_newshour_2026_poster.jpg',
  logoBanner: false,
  featured: true,
  category: 'media',
  en: {
    badge: 'Media',
    title: 'FOUND on BBC Newshour | BBC World Service',
    body: '<p>Searching sister <strong>Indira Navarro</strong> and FOUND’s co-director <strong>Miguel Moctezuma</strong> spoke to the <strong>BBC World Service</strong> about <a href="#story-of-the-missing-bath-2026"><em>The Story of the Missing</em></a>, the new permanent exhibition at the <strong>University of Bath</strong>. It shows objects that belonged to disappeared loved ones in Mexico, donated by their families.</p><p>They also talked about FOUND’s recent finding using artificial intelligence, and about how FOUND builds technology together with searching families to support the search for disappeared persons in Mexico.</p>'
  },
  es: {
    badge: 'Medios',
    title: 'FOUND en BBC Newshour | BBC World Service',
    body: '<p>La hermana buscadora <strong>Indira Navarro</strong> y el codirector de FOUND, <strong>Miguel Moctezuma</strong>, hablaron con el <strong>BBC World Service</strong> sobre <a href="#story-of-the-missing-bath-2026"><em>The Story of the Missing</em></a>, la nueva exposición permanente de la <strong>Universidad de Bath</strong>. La exposición muestra objetos que pertenecieron a personas desaparecidas en México, donados por sus familias.</p><p>También hablaron del hallazgo reciente de FOUND con inteligencia artificial y de cómo FOUND construye tecnología junto con las familias buscadoras para apoyar la búsqueda de personas desaparecidas en México.</p>'
  }
},
{
  id: 'jorge-bear-2026',
  date: '2026-12-24',
  image: '/images/jorge_bear_2026_card.jpg',
  slides: ['/images/jorge_bear_2026/slide-1.jpg', '/images/jorge_bear_2026/slide-2.jpg', '/images/jorge_bear_2026/slide-3.jpg'],
  logoBanner: false,
  featured: true,
  category: 'partnership',
  en: {
    badge: 'Memory',
    title: '“The hug we need to give our sons and daughters”: the bear made from Jorge’s shirt',
    slideAlts: ['Mtra. Guillermina Camacho embraces the gingham bear made from the shirt of her son Jorge. Text in Spanish: The hug we need to give our sons and daughters, the one their absence will not let us give.', 'The bear beside a photograph of Jorge wearing the same shirt, and a close-up of the bear. Text in Spanish: Jorge would be an oncologist. He disappeared on his 17th birthday.', 'The words of Mtra. Guille in Spanish, and the bear’s journey: Zacatecas; Oxford, August 2026; Bath, December 2026. Jorge, we are still searching for you. Until we find you!'],
    body: '<p><strong>Mtra. Guillermina Camacho</strong>, of the collective <strong>Siguiendo tu Rastro con Amor</strong> in Zacatecas and a member of FOUND’s Advisory Board, donated this bear, made from the shirt of her son, <strong>Jorge Alberto Salinas Camacho</strong>.</p><p>Jorge disappeared in Zacatecas on 24 March 2017, the day he turned 17. He was still at school and loved world literature. He would be an oncologist. Almost ten years on, his mother is still searching for him.</p><blockquote><p>“The bears, made from clothing of our disappeared treasures, are the embrace we need to give our sons and daughters when we miss them, the one their absence will not let us give. It is a hug of love across the distance.”</p></blockquote><p>In August the bear was part of the <a href="#tree-of-hope-oxford-2026">Tree of Hope</a> at the University of Oxford. It is now in <a href="#story-of-the-missing-bath-2026"><em>The Story of the Missing</em></a>, a permanent exhibition at the University of Bath.</p><p><strong>Jorge, we are still searching for you. Until we find you!</strong></p>'
  },
  es: {
    badge: 'Memoria',
    title: '“El abrazo que necesitamos darles a nuestros hijos e hijas”: el osito hecho con la camisa de Jorge',
    slideAlts: ['La Mtra. Guillermina Camacho abraza el osito de cuadros hecho con la camisa de su hijo Jorge. Texto: El abrazo que necesitamos darles a nuestros hijos e hijas. El que su ausencia no nos deja darles.', 'El osito junto a una foto de Jorge con la misma camisa, y el osito de cerca. Texto: Jorge sería oncólogo. Desapareció en Zacatecas el 24 de marzo de 2017, el día en que cumplía 17 años.', 'Palabras de la Mtra. Guille y el recorrido del osito: Zacatecas; Oxford, agosto de 2026; Bath, diciembre de 2026. Jorge, te seguimos buscando. ¡Hasta encontrarte!'],
    body: '<p>La <strong>Mtra. Guillermina Camacho</strong>, del colectivo <strong>Siguiendo tu Rastro con Amor</strong>, en Zacatecas, e integrante del Consejo Asesor de FOUND, donó este osito, hecho con la camisa de su hijo, <strong>Jorge Alberto Salinas Camacho</strong>.</p><p>Jorge desapareció en Zacatecas el 24 de marzo de 2017, el día en que cumplía 17 años. Estudiaba la preparatoria y amaba la literatura universal. Sería oncólogo. Casi diez años después, su mamá lo sigue buscando.</p><blockquote><p>“Los osos, hechos con la ropa de nuestros tesoros desaparecidos, son el abrazo que necesitamos darles a nuestros hijos e hijas cuando los extrañamos, el que su ausencia no nos deja darles. Es un abrazo de amor a la distancia.”</p></blockquote><p>En agosto, el osito estuvo en el <a href="#tree-of-hope-oxford-2026">Árbol de la Esperanza</a>, en la Universidad de Oxford. Hoy está en <a href="#story-of-the-missing-bath-2026"><em>The Story of the Missing</em></a>, exposición permanente de la Universidad de Bath.</p><p><strong>Jorge, te seguimos buscando. ¡Hasta encontrarte!</strong></p>'
  }
},
{
  "id": "books-volumes-2-3-2026",
  "date": "2026-12-13",
  "image": "/images/news_books_vol2_vol3_2026.jpg",
  "logoBanner": false,
  "fullImage": true,
  "featured": true,
  "category": "partnership",
  "en": {
    "badge": "Publication",
    "title": "Volumes 2 and 3 of <em>Interpreting Nature to Locate Those We Are Missing</em> are out",
    "body": "<p>The books were presented to search collectives and then at the Guadalajara International Book Fair (FIL) in December 2026.</p><figure><img src=\"/images/books_presentation_2026/fil-panel.jpg\" alt=\"Six speakers at a long table in front of the FIL backdrop, with photographs of missing people and soil samples displayed in front of them\" loading=\"lazy\"><figcaption>Presenting the books at the Guadalajara International Book Fair (FIL). Photo: espaciotelevision.</figcaption></figure><div class=\"fig-pair\"><figure><img src=\"/images/books_presentation_2026/reading.jpg\" alt=\"Guadalupe Aguilar, standing with a microphone, reads aloud from one of the books, beside a row of seated listeners\" loading=\"lazy\"><figcaption>Madre buscadora Guadalupe Aguilar during the presentation.</figcaption></figure><figure><img src=\"/images/books_presentation_2026/fil-table.jpg\" alt=\"The speakers at the table above a banner of the collective Manos Buscadoras covered in search posters\" loading=\"lazy\"><figcaption>The panel, with the banner of the collective Manos Buscadoras.</figcaption></figure></div><p>Two new volumes are now free to read and download, chapter by chapter.</p><p><strong>Volume 2, <em>Territorial suitability for burial: landscapes before the grave</em></strong>, reads the land before the grave: landscapes, soils, relief and territorial suitability models that guide where to search, the cases where these methods helped find people, and what universities and public policy owe to the search. Its prologue is by <a href=\"/team/luis-fondebrider/\">Luis Fondebrider</a>, co-founder of the Argentine Forensic Anthropology Team (EAAF) and FOUND advisor.</p><p><strong>Volume 3, <em>Effects of burial on the landscape</em></strong>, asks what changes, and what remains, after a clandestine burial: geophysics, LiDAR, multispectral, hyperspectral and thermal imagery, soil science, botany, entomology and experimental taphonomy across five experimental sites in Jalisco.</p><p>The volumes bring together members of search collectives and of UNAM, Universidad de Guadalajara, the British Embassy in Mexico City, Colombia’s Search Unit for Persons Deemed Disappeared (UBPD), Mexico’s National Search Commission, the Jalisco Search Commission, CentroGeo, the University of Oxford, the National Polytechnic Institute and UPZMG.</p><figure class=\"fig-tall\"><img src=\"/images/books_presentation_2026/cami-manos-buscadoras.jpg\" alt=\"Photo of a page of volume 2 with the authors’ portraits and short bios, among them María del Carmen Meza Ponce, member of the collective Manos Buscadoras. Text over the photo reads: Por y para ti, mi gallo fino.\" loading=\"lazy\"><figcaption>Cami, from Manos Buscadoras de Jalisco, co-author with Miguel Moctezuma of a chapter in volume 2, “From a local effort to a global project”.</figcaption></figure><p><a class=\"register-btn\" href=\"/publications/#books\">Read the books →</a></p>"
  },
  "es": {
    "badge": "Publicación",
    "title": "Ya están disponibles los volúmenes 2 y 3 de <em>Interpretar la naturaleza para encontrar a quienes nos faltan</em>",
    "body": "<p>Los libros se presentaron ante colectivos de búsqueda y después en la Feria Internacional del Libro de Guadalajara (FIL), en diciembre de 2026.</p><figure><img src=\"/images/books_presentation_2026/fil-panel.jpg\" alt=\"Seis ponentes en una mesa larga frente al fondo de la FIL, con fotografías de personas desaparecidas y muestras de suelo al frente\" loading=\"lazy\"><figcaption>Presentación de los libros en la Feria Internacional del Libro de Guadalajara (FIL). Foto: espaciotelevision.</figcaption></figure><div class=\"fig-pair\"><figure><img src=\"/images/books_presentation_2026/reading.jpg\" alt=\"Guadalupe Aguilar, de pie y con micrófono, lee en voz alta uno de los libros junto a una fila de asistentes sentados\" loading=\"lazy\"><figcaption>La madre buscadora Guadalupe Aguilar durante la presentación.</figcaption></figure><figure><img src=\"/images/books_presentation_2026/fil-table.jpg\" alt=\"Los ponentes en la mesa, sobre una manta del colectivo Manos Buscadoras cubierta de fichas de búsqueda\" loading=\"lazy\"><figcaption>La mesa, con la manta del colectivo Manos Buscadoras.</figcaption></figure></div><p>Dos nuevos volúmenes ya pueden leerse y descargarse gratis, capítulo por capítulo.</p><p><strong>Volumen 2, <em>Aptitud territorial para inhumación, paisajes de antes de la fosa</em></strong>, lee el territorio antes de la fosa: paisajes, suelos, relieve y modelos de aptitud territorial que orientan dónde buscar, los casos en que estos métodos ayudaron a encontrar personas, y lo que la universidad y la política pública deben a la búsqueda. El prólogo es de <a href=\"/team/luis-fondebrider/\">Luis Fondebrider</a>, cofundador del Equipo Argentino de Antropología Forense (EAAF) y asesor de FOUND.</p><p><strong>Volumen 3, <em>Efectos de la inhumación en el paisaje</em></strong>, pregunta qué cambia, y qué permanece, después de una inhumación clandestina: geofísica, LiDAR, imágenes multiespectrales, hiperespectrales y térmicas, ciencia del suelo, botánica, entomología y tafonomía experimental en cinco sitios de experimentación en Jalisco.</p><p>Los volúmenes reúnen a integrantes de colectivos de búsqueda y de la UNAM, la Universidad de Guadalajara, la Embajada Británica en la Ciudad de México, la Unidad de Búsqueda de Personas dadas por Desaparecidas de Colombia (UBPD), la Comisión Nacional de Búsqueda de México, la Comisión de Búsqueda de Personas del Estado de Jalisco, CentroGeo, la Universidad de Oxford, el Instituto Politécnico Nacional y la UPZMG.</p><figure class=\"fig-tall\"><img src=\"/images/books_presentation_2026/cami-manos-buscadoras.jpg\" alt=\"Foto de una página del volumen 2 con los retratos y semblanzas de sus autores, entre ellos María del Carmen Meza Ponce, integrante del Colectivo Manos Buscadoras. Sobre la foto se lee: Por y para ti, mi gallo fino.\" loading=\"lazy\"><figcaption>Cami, de Manos Buscadoras de Jalisco, escribió con Miguel Moctezuma un capítulo del volumen 2, «De un esfuerzo local a un proyecto global».</figcaption></figure><p><a class=\"register-btn\" href=\"/publications/#books\">Leer los libros →</a></p>"
  }
},
{
  id: 'books-press-fil-2026',
  date: '2026-12-05',
  image: '/images/news_books_press_fil_2026.jpg',
  logoBanner: false,
  fullImage: true,
  featured: true,
  category: 'coverage',
  en: {
    badge: 'Coverage',
    title: 'Volumes 2 and 3 in the press: the presentation at the Guadalajara book fair',
    body: '<p>On 3 December 2026, volumes 2 and 3 of <em>Interpreting Nature to Locate Those We Are Missing</em> were presented at the <strong>Guadalajara International Book Fair (FIL)</strong>. Mexican media covered the presentation:</p><ul><li><strong>La Crónica de Hoy:</strong> <a href="https://www.cronica.com.mx/jalisco/guadalajara/2026/12/04/utilizan-ciencia-y-tecnologia-para-fortalecer-la-busqueda-de-personas-desaparecidas-en-jalisco/" target="_blank" rel="noopener noreferrer" lang="es">Utilizan ciencia y tecnología para fortalecer la búsqueda de personas desaparecidas en Jalisco</a></li><li><strong>Meridiano Vallarta:</strong> <a href="https://vallarta.meridiano.mx/2026/12/05/presenta-cobupej-dos-libros-en-la-fil/" target="_blank" rel="noopener noreferrer" lang="es">Presenta COBUPEJ dos libros en la FIL</a></li><li><strong>Jalisco TV:</strong> <a href="https://jaliscotv.com/fil-dos-libros-cobupej/" target="_blank" rel="noopener noreferrer" lang="es">Presentan en la FIL dos libros con herramientas científicas para la búsqueda de personas desaparecidas</a></li><li><strong>Tercera Vía:</strong> <a href="https://terceravia.mx/2026/12/presenta-cobupej-en-la-fil-dos-libros-que-aportan-herramientas-cientificas-para-la-busqueda-de-personas/" target="_blank" rel="noopener noreferrer" lang="es">Presenta COBUPEJ, en la FIL, dos libros que aportan herramientas científicas para la búsqueda de personas</a></li></ul><p><strong>From the co-publisher:</strong> <a href="https://editorial.centrogeo.edu.mx/libros/news/3/" target="_blank" rel="noopener noreferrer">CentroGeo’s announcement</a></p><p><a class="register-btn" href="/publications/#books">Read the books →</a></p><p><small>Photo: espaciotelevision.</small></p>'
  },
  es: {
    badge: 'Cobertura',
    title: 'Los volúmenes 2 y 3 en la prensa: la presentación en la FIL Guadalajara',
    body: '<p>El 3 de diciembre de 2026 se presentaron los volúmenes 2 y 3 de <em>Interpretar la naturaleza para encontrar a quienes nos faltan</em> en la <strong>Feria Internacional del Libro de Guadalajara (FIL)</strong>. Medios mexicanos cubrieron la presentación:</p><ul><li><strong>La Crónica de Hoy:</strong> <a href="https://www.cronica.com.mx/jalisco/guadalajara/2026/12/04/utilizan-ciencia-y-tecnologia-para-fortalecer-la-busqueda-de-personas-desaparecidas-en-jalisco/" target="_blank" rel="noopener noreferrer" lang="es">Utilizan ciencia y tecnología para fortalecer la búsqueda de personas desaparecidas en Jalisco</a></li><li><strong>Meridiano Vallarta:</strong> <a href="https://vallarta.meridiano.mx/2026/12/05/presenta-cobupej-dos-libros-en-la-fil/" target="_blank" rel="noopener noreferrer" lang="es">Presenta COBUPEJ dos libros en la FIL</a></li><li><strong>Jalisco TV:</strong> <a href="https://jaliscotv.com/fil-dos-libros-cobupej/" target="_blank" rel="noopener noreferrer" lang="es">Presentan en la FIL dos libros con herramientas científicas para la búsqueda de personas desaparecidas</a></li><li><strong>Tercera Vía:</strong> <a href="https://terceravia.mx/2026/12/presenta-cobupej-en-la-fil-dos-libros-que-aportan-herramientas-cientificas-para-la-busqueda-de-personas/" target="_blank" rel="noopener noreferrer" lang="es">Presenta COBUPEJ, en la FIL, dos libros que aportan herramientas científicas para la búsqueda de personas</a></li></ul><p><strong>De la institución coeditora:</strong> <a href="https://editorial.centrogeo.edu.mx/libros/news/3/" target="_blank" rel="noopener noreferrer">anuncio de CentroGeo</a></p><p><a class="register-btn" href="/publications/#books">Leer los libros →</a></p><p><small>Foto: espaciotelevision.</small></p>'
  }
},
{
  "id": "story-of-the-missing-bath-2026",
  "date": "2026-12-07",
  "image": "/images/story_missing_bath_2026_card.jpg",
  "logoBanner": false,
  "fullImage": true,
  "featured": true,
  "category": "partnership",
  "en": {
    "badge": "Exhibition",
    "title": "A T-shirt from Jalisco and a teddy bear from Zacatecas join a permanent exhibition in the UK",
    "body": "<p>Through FOUND, objects of memory from Mexico’s searching families are now part of <em>The Story of the Missing</em>, a new permanent exhibition at the <strong>University of Bath</strong> on the international humanitarian response to disappearance. It complements Chantal Meza’s art installation <em>State of Disappearance</em> in the same building.</p><p>On Monday 7 December, <strong>Indira Navarro</strong>, leader of the collective <strong>Guerreros Buscadores de Jalisco</strong>, took part in the opening. She travelled as a Mexican <em>buscadora</em> to speak about the situation in Mexico, and to open the exhibition alongside <strong>Martha Machiek</strong> from South Sudan, <strong>Brad Evans</strong>, the University of Bath, the <strong>British Red Cross</strong> and the <strong>International Committee of the Red Cross (ICRC)</strong>.</p><figure><img src=\"/images/story_missing_bath_2026/opening-speech.jpg\" alt=\"Indira Navarro speaking into a microphone at the opening, with Miguel Moctezuma beside her\" loading=\"lazy\"><figcaption>Indira Navarro speaks at the opening, with Miguel Moctezuma, Co-director of FOUND, interpreting. Photo: University of Bath.</figcaption></figure><div class=\"fig-pair land\"><figure><img src=\"/images/story_missing_bath_2026/exhibition-wall.jpg\" alt=\"Black exhibition wall headed The Story of the Missing, beside a large black-and-white photograph\" loading=\"lazy\"><figcaption><em>The Story of the Missing: An Humanitarian Response to Disappearance</em>.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/opening-corridor.jpg\" alt=\"Guests talking in the exhibition corridor beside a display case\" loading=\"lazy\"><figcaption>Guests at the opening on 7 December.</figcaption></figure></div><p><strong>A T-shirt from Rancho Izaguirre</strong></p><p>In the case “Objects of memory and the traces of absence” is the T-shirt Indira wore on 5 March 2025, the day Guerreros Buscadores de Jalisco discovered Rancho Izaguirre in Teuchitlán, Jalisco. On the front is her brother, <strong>Jesús Hernán Navarro Lugo</strong>, a psychologist and father, who disappeared in September 2015 at the age of 28.</p><div class=\"fig-pair\"><figure><img src=\"/images/story_missing_bath_2026/indira-cabinet.jpg\" alt=\"Indira Navarro beside the display case holding the teddy bear and the T-shirt with her brother’s photograph\" loading=\"lazy\"><figcaption>Indira beside the case. Her T-shirt is on the middle shelf, the bear above.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/indira-portrait.jpg\" alt=\"Indira Navarro in front of the exhibition text, wearing a shirt printed with missing-person posters\" loading=\"lazy\"><figcaption>Her sleeve reads <em>Hermana buscadora</em>: searching sister.</figcaption></figure></div><p><strong>A teddy bear made from Jorge’s shirt</strong></p><p>The second piece is a teddy bear donated by <strong>Mtra. Guillermina Camacho</strong>, made from a shirt belonging to her son, <strong>Jorge Alberto Salinas Camacho</strong>, who disappeared in Zacatecas on 24 March 2017. Jorge was still at school and wanted to become an oncologist. More than nine and a half years on, his whereabouts remain unknown. The exhibition quotes the letter with which Guillermina donated the bear:</p><blockquote><p>“These bears, which searching mothers make together, bring families close to their loved ones at the moments when absence weighs heaviest, because the garment keeps the scent and presence of the person who is missing.”</p></blockquote><p>Guillermina leads the collective <strong>Siguiendo tu Rastro con Amor</strong> in Zacatecas. She also donated an embroidered hoop, “Bordando memorias” (Embroidering memories).</p><div class=\"fig-pair\"><figure><img src=\"/images/story_missing_bath_2026/bear-and-photo.jpg\" alt=\"A gingham teddy bear beside a photograph of a young man wearing the same gingham shirt\" loading=\"lazy\"><figcaption>The bear beside a photograph of Jorge wearing the same shirt.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/embroidered-hoop.jpg\" alt=\"Embroidered hoop showing a woman crouching in a field with a probing rod and a rose, beside a trail of footprints\" loading=\"lazy\"><figcaption>The embroidered hoop “Bordando memorias”, also donated by Mtra. Guillermina Camacho.</figcaption></figure></div><p><strong>“¿Dónde están?”</strong></p><p>The exhibition also holds two pieces from the Mexican collective <strong>Corazones Robados</strong>: an embroidered heart bearing the name of Ricardo Mejía, and a hand-woven banner asking “¿Dónde están?” (Where are they?), carried at marches, public events and protests. Sisters Lizeth and Carmen Cardona Martínez founded the collective after their father, Gersaín Cardona Martínez, disappeared on 21 March 2009 in Piedras Negras, Coahuila, together with 11 other paint sellers from Ecatepec and Mexico City. In the label, they explain that embroidery lets them say what words often cannot: each stitch carries their father’s story and their anger, and is also a symbol of resistance. Families, in their words, never stop asking, never stop naming them and never get used to their absence.</p><figure class=\"fig-land\"><img src=\"/images/story_missing_bath_2026/donde-estan.jpg\" alt=\"Framed cream cloth banner with the words ¿Dónde están? embroidered in red\" loading=\"lazy\"><figcaption>The banner by Corazones Robados, used at marches and protests.</figcaption></figure><p><strong>How the pieces reached Bath</strong></p><p>They arrived through FOUND, our humanitarian technology programme that searches for people reported missing in Mexico and Colombia, using a methodology co-produced with searching families. Indira Navarro and Mtra. Guillermina Camacho both sit on FOUND’s Advisory Board.</p><div class=\"fig-pair land\"><figure><img src=\"/images/story_missing_bath_2026/opening-group.jpg\" alt=\"Speakers and guests standing in a line in front of the exhibition wall\" loading=\"lazy\"><figcaption>Indira Navarro with speakers and guests at the opening.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/opening-welcome.jpg\" alt=\"Martha Machiek and Indira Navarro greeting each other with an embrace\" loading=\"lazy\"><figcaption>Martha Machiek and Indira at the opening.</figcaption></figure></div><p>The T-shirt and the bear are now permanently installed in the University of Bath’s Chancellors’ Building, alongside objects from countries including Northern Ireland, Bosnia, Nigeria and South Sudan.</p><div class=\"partner-logos\"><img class=\"pl-tall\" src=\"/images/logo_FOUND_pin.png\" alt=\"FOUND\"><img class=\"pl-tall\" src=\"/images/logos/guerreros_buscadores.png\" alt=\"Guerreros Buscadores de Jalisco\"><img class=\"pl-tall\" src=\"/images/logos/siguiendo_tu_rastro_con_amor.png\" alt=\"Siguiendo tu Rastro con Amor\"><img class=\"pl-tall\" src=\"/images/logos/corazones_robados.png\" alt=\"Corazones Robados\"></div>"
  },
  "es": {
    "badge": "Exposición",
    "title": "Una playera de Jalisco y un osito de Zacatecas se suman a una exposición permanente en Reino Unido",
    "body": "<p>A través de FOUND, objetos de memoria de las familias buscadoras de México forman parte de <em>The Story of the Missing</em> (La historia de quienes nos faltan), una nueva exposición permanente en la <strong>Universidad de Bath</strong> sobre la respuesta humanitaria internacional a la desaparición de personas. La exposición complementa la muestra artística <em>State of Disappearance</em>, de Chantal Meza, instalada en el mismo edificio.</p><p>El lunes 7 de diciembre, <strong>Indira Navarro</strong>, líder del colectivo <strong>Guerreros Buscadores de Jalisco</strong>, participó en la inauguración. Viajó como buscadora mexicana para hablar del caso de México e inaugurar la exhibición junto a <strong>Martha Machiek</strong>, de Sudán del Sur, <strong>Brad Evans</strong>, la Universidad de Bath, la <strong>Cruz Roja Británica</strong> y el <strong>Comité Internacional de la Cruz Roja (CICR)</strong>.</p><figure><img src=\"/images/story_missing_bath_2026/opening-speech.jpg\" alt=\"Indira Navarro habla ante un micrófono en la inauguración, con Miguel Moctezuma a su lado\" loading=\"lazy\"><figcaption>Indira Navarro habla en la inauguración; Miguel Moctezuma, codirector de FOUND, interpreta. Foto: Universidad de Bath.</figcaption></figure><div class=\"fig-pair land\"><figure><img src=\"/images/story_missing_bath_2026/exhibition-wall.jpg\" alt=\"Muro negro de la exposición con el título The Story of the Missing, junto a una gran fotografía en blanco y negro\" loading=\"lazy\"><figcaption><em>The Story of the Missing: An Humanitarian Response to Disappearance</em>.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/opening-corridor.jpg\" alt=\"Asistentes conversan en el pasillo de la exposición junto a una vitrina\" loading=\"lazy\"><figcaption>Asistentes a la inauguración, el 7 de diciembre.</figcaption></figure></div><p><strong>Una playera del Rancho Izaguirre</strong></p><p>En la vitrina “Objetos de memoria y las huellas de la ausencia” se exhibe la playera que Indira llevaba puesta el 5 de marzo de 2025, el día en que Guerreros Buscadores de Jalisco descubrió el Rancho Izaguirre, en Teuchitlán, Jalisco. Al frente lleva la fotografía de su hermano, <strong>Jesús Hernán Navarro Lugo</strong>, psicólogo y padre de familia, desaparecido en septiembre de 2015 cuando tenía 28 años.</p><div class=\"fig-pair\"><figure><img src=\"/images/story_missing_bath_2026/indira-cabinet.jpg\" alt=\"Indira Navarro junto a la vitrina con el osito y la playera con la foto de su hermano\" loading=\"lazy\"><figcaption>Indira junto a la vitrina. Su playera está en el estante del centro; el osito, arriba.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/indira-portrait.jpg\" alt=\"Indira Navarro frente a los textos de la exposición, con una camiseta estampada con fichas de búsqueda\" loading=\"lazy\"><figcaption>En la manga se lee <em>Hermana buscadora</em>.</figcaption></figure></div><p><strong>Un osito hecho con la camisa de Jorge</strong></p><p>La otra pieza es un osito de peluche donado por la <strong>Mtra. Guillermina Camacho</strong>, hecho con una prenda de su hijo, <strong>Jorge Alberto Salinas Camacho</strong>, desaparecido en Zacatecas el 24 de marzo de 2017. Jorge, entonces estudiante de preparatoria, quería ser oncólogo. Más de nueve años y medio después, su paradero sigue sin conocerse. La exposición retoma la carta con la que la Mtra. Guillermina donó la pieza:</p><blockquote><p>“Estos ositos, que las madres buscadoras hacen juntas, acercan a las familias a sus seres queridos en los momentos en que la ausencia pesa más, porque la prenda conserva el olor y la presencia de quien falta.”</p></blockquote><p>La Mtra. Guillermina encabeza el colectivo <strong>Siguiendo tu Rastro con Amor</strong>, en Zacatecas. También donó un bastidor bordado, “Bordando memorias”.</p><div class=\"fig-pair\"><figure><img src=\"/images/story_missing_bath_2026/bear-and-photo.jpg\" alt=\"Un osito de tela a cuadros junto a la fotografía de un joven con la misma camisa a cuadros\" loading=\"lazy\"><figcaption>El osito junto a una fotografía de Jorge con la misma camisa.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/embroidered-hoop.jpg\" alt=\"Bastidor bordado con una mujer agachada en el campo, con una varilla y una rosa, junto a un rastro de huellas\" loading=\"lazy\"><figcaption>El bastidor “Bordando memorias”, también donado por la Mtra. Guillermina Camacho.</figcaption></figure></div><p><strong>“¿Dónde están?”</strong></p><p>La exposición reúne también dos piezas del colectivo mexicano <strong>Corazones Robados</strong>: un corazón bordado con el nombre de Ricardo Mejía y un manto tejido a mano con la pregunta “¿Dónde están?”, usado en marchas, actos públicos y protestas. Lizeth y Carmen Cardona Martínez fundaron el colectivo tras la desaparición de su padre, Gersaín Cardona Martínez, el 21 de marzo de 2009 en Piedras Negras, Coahuila, junto con otros 11 vendedores de pintura de Ecatepec y la Ciudad de México. En la cédula, las hermanas explican que el bordado les permite decir lo que muchas veces no pueden decir con palabras, que cada puntada carga la historia de su padre y también su rabia, y que es al mismo tiempo un símbolo de resistencia. Las familias, en sus palabras, no dejan de preguntar, no dejan de nombrarlos y no se acostumbran a su ausencia.</p><figure class=\"fig-land\"><img src=\"/images/story_missing_bath_2026/donde-estan.jpg\" alt=\"Manto de tela color crudo enmarcado, con las palabras ¿Dónde están? bordadas en rojo\" loading=\"lazy\"><figcaption>El manto de Corazones Robados, usado en marchas y protestas.</figcaption></figure><p><strong>Cómo llegaron las piezas a Bath</strong></p><p>Llegaron a través de FOUND, nuestro programa de tecnología humanitaria que busca a personas reportadas como desaparecidas en México y Colombia con una metodología coproducida con las familias buscadoras. Indira Navarro y la Mtra. Guillermina Camacho forman parte de su Consejo Asesor.</p><div class=\"fig-pair land\"><figure><img src=\"/images/story_missing_bath_2026/opening-group.jpg\" alt=\"Ponentes e invitados de pie frente al muro de la exposición\" loading=\"lazy\"><figcaption>Indira Navarro con ponentes e invitados en la inauguración.</figcaption></figure><figure><img src=\"/images/story_missing_bath_2026/opening-welcome.jpg\" alt=\"Martha Machiek e Indira Navarro se saludan con un abrazo\" loading=\"lazy\"><figcaption>Martha Machiek e Indira en la inauguración.</figcaption></figure></div><p>La playera y el osito quedan instalados permanentemente en el Chancellors’ Building de la Universidad de Bath, junto a objetos de países como Irlanda del Norte, Bosnia, Nigeria y Sudán del Sur.</p><div class=\"partner-logos\"><img class=\"pl-tall\" src=\"/images/logo_FOUND_pin.png\" alt=\"FOUND\"><img class=\"pl-tall\" src=\"/images/logos/guerreros_buscadores.png\" alt=\"Guerreros Buscadores de Jalisco\"><img class=\"pl-tall\" src=\"/images/logos/siguiendo_tu_rastro_con_amor.png\" alt=\"Siguiendo tu Rastro con Amor\"><img class=\"pl-tall\" src=\"/images/logos/corazones_robados.png\" alt=\"Corazones Robados\"></div>"
  }
},
{
  id: 'manos-buscadoras-ai-search-2026',
  date: '2026-11-11',
  image: '/images/manos_buscadoras_ai_finding_2026.jpg',
  instagram: 'DfnljlrnzFn',
  logoBanner: false,
  featured: true,
  category: 'field',
  en: {
    badge: 'From the buscadoras',
    title: 'Colectivo Manos Buscadoras on the AI-guided search that located two missing persons in Zapopan, Jalisco',
    body: '<p>The mothers of the <strong>Colectivo Manos Buscadoras</strong> shared on Instagram their account of the July 2026 search in <strong>Zapopan, Jalisco</strong>, where an experimental search guided by artificial intelligence and satellite imagery made it possible to locate two missing persons. FOUND, <strong>CentroGeo</strong>, the <strong>Jalisco Search Commission (COBUPEJ)</strong> and the <strong>National Guard</strong> took part in the field.</p><p>In their words:</p><blockquote><p>“The tool learned from us, the buscadoras, and from the scientists and authorities we work with in FOUND. It is free and for humanitarian purposes.”</p><p>“It already operates at the National Search Commission (CNB), the Jalisco Search Commission (COBUPEJ) and Colombia’s Search Unit for Persons Deemed Missing (UBPD). In the coming months it will reach at least three more states.”</p><p>“Searching is the responsibility of the State. We collaborate so that searches are faster and carry less risk.”</p><p>“Much of what the CentroGeo and FOUND platform knows, it learned from the search collectives and from context analysis at COBUPEJ. <strong>We are part of FOUND.</strong>”</p></blockquote><p>The next searches will be announced in real time through the collectives. <a href="#jalisco-ml-finding-2026">Read how the search areas were proposed</a>.</p><div class="partner-logos"><img class="pl-tall" src="/images/logos/manos_buscadoras.png" alt="Colectivo Manos Buscadoras"><img class="pl-tall" src="/images/logos/guerreros_buscadores.png" alt="Guerreros Buscadores de Jalisco"></div>'
  },
  es: {
    badge: 'Desde las buscadoras',
    title: 'El Colectivo Manos Buscadoras cuenta la búsqueda guiada por inteligencia artificial que localizó a dos personas en Zapopan, Jalisco',
    body: '<p>Las madres del <strong>Colectivo Manos Buscadoras</strong> compartieron en Instagram su relato de la búsqueda de julio de 2026 en <strong>Zapopan, Jalisco</strong>, donde una búsqueda experimental guiada por inteligencia artificial e imágenes satelitales permitió localizar a dos personas desaparecidas. Participaron en campo FOUND, <strong>CentroGeo</strong>, la <strong>Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ)</strong> y la <strong>Guardia Nacional</strong>.</p><p>En sus palabras:</p><blockquote><p>“La herramienta aprendió de nosotras, las buscadoras, y de las personas científicas y autoridades con quienes colaboramos en FOUND. Es gratuita y con fines humanitarios.”</p><p>“Ya opera en la Comisión Nacional de Búsqueda (CNB), la Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ) y la Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD) de Colombia. En los próximos meses llegará al menos a tres estados más.”</p><p>“Buscar es responsabilidad del Estado. Colaboramos para que la búsqueda sea más rápida y con menos riesgo.”</p><p>“Mucho de lo que sabe la plataforma de CentroGeo y FOUND lo aprendió de los colectivos de búsqueda y del análisis de contexto en la COBUPEJ. <strong>Nosotras somos parte de FOUND.</strong>”</p></blockquote><p>Las próximas búsquedas se darán a conocer en tiempo real a través de los colectivos. <a href="#jalisco-ml-finding-2026">Lee cómo se propusieron las zonas de búsqueda</a>.</p><div class="partner-logos"><img class="pl-tall" src="/images/logos/manos_buscadoras.png" alt="Colectivo Manos Buscadoras"><img class="pl-tall" src="/images/logos/guerreros_buscadores.png" alt="Guerreros Buscadores de Jalisco"></div>'
  }
},
{
  id: 'when-words-become-search-2026',
  date: '2026-11-09',
  image: '/images/when_words_become_search_2026.jpg',
  logoBanner: false,
  fullImage: true,
  link: 'https://www.bsg.ox.ac.uk/events/when-words-become-search',
  featured: true,
  category: 'partnership',
  en: {
    badge: 'Event',
    title: 'When Words Become a Search: a screening of the UBPD documentary <em>Cuando la palabra se hace búsqueda</em> at the University of Oxford',
    body: '<p><strong>When Words Become a Search</strong>: a documentary screening and conversation at the <strong>Blavatnik School of Government, University of Oxford</strong>.</p><p>Ten years on from Colombia’s 2016 Peace Agreement, FOUND and the <strong>Oxford Institute of Technology and Justice</strong>, together with the <strong>Frontier Tech Hub</strong> and the <strong>Oxford Colombian Society</strong>, are screening <em>Cuando la palabra se hace búsqueda</em>, a new documentary by <strong>Colombia’s Search Unit for Persons Deemed Missing (UBPD)</strong>, the body the Agreement created.</p><p>Directed by <strong>Frank Benítez Peña</strong>, the one-hour film follows people who took part in Colombia’s armed conflict and have chosen to share what they know with the Unit’s humanitarian search. Through their meetings with families of the disappeared, it shows how truth, once shared, can ease suffering and dignify memory, and how technology is becoming part of the search.</p><p>After the screening, a conversation with:</p><ul><li><strong>Luz Janeth Forero</strong>, Director of the UBPD</li><li><a href="/team/luis-fondebrider/">Luis Fondebrider</a>, co-founder of the Nobel Peace Prize–nominated Argentine Forensic Anthropology Team (EAAF) and former head of the ICRC’s Forensic Unit</li><li><strong>Professor Philippa Webb</strong>, Director of the Oxford Institute of Technology and Justice</li></ul><p>They will reflect on the UBPD’s work, on what forensic science brings to the search for the disappeared, and on how technology can widen access to justice, strengthen accountability and move international law forward in the digital age. A drinks reception follows.</p><ul><li>🗓 Thursday 26 November 2026, 17:30–19:30 (UK)</li><li>📍 In person at the Blavatnik School of Government, Oxford · also online</li><li>🎟 Free and open to the public · registration required</li></ul><div class="partner-logos"><img class="pl-tall" src="/images/logo_FOUND_pin.png" alt="FOUND"><img class="pl-wide" src="/images/logos/ubpd.png" alt="Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)"><img class="pl-tall" src="/images/logos/oxford_colombian_society.png" alt="Oxford Colombian Society"><img src="/images/logos/blavatnik_school_of_government.png" alt="Blavatnik School of Government, University of Oxford"><img src="/images/logos/frontier_tech_hub.png" alt="Frontier Tech Hub"></div><p><a class="register-btn" href="https://www.bsg.ox.ac.uk/events/when-words-become-search" target="_blank" rel="noopener noreferrer">Register here ↗</a></p>'
  },
  es: {
    badge: 'Evento',
    title: 'Cuando la palabra se hace búsqueda: proyección del documental de la UBPD en la Universidad de Oxford',
    body: '<p><strong>Cuando la palabra se hace búsqueda</strong>: proyección de un documental y conversatorio en la <strong>Blavatnik School of Government de la Universidad de Oxford</strong>.</p><p>A diez años del Acuerdo de Paz de 2016 en Colombia, FOUND y el <strong>Oxford Institute of Technology and Justice</strong>, junto con el <strong>Frontier Tech Hub</strong> y la <strong>Oxford Colombian Society</strong>, proyectan <em>Cuando la palabra se hace búsqueda</em>, el nuevo documental de la <strong>Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)</strong> de Colombia, creada por el Acuerdo.</p><p>Dirigida por <strong>Frank Benítez Peña</strong>, la película de una hora acompaña a personas que participaron en el conflicto armado colombiano y que decidieron compartir lo que saben con la búsqueda humanitaria de la Unidad. A través de sus encuentros con familias de personas desaparecidas, muestra cómo la verdad compartida puede aliviar el dolor y dignificar la memoria, y cómo la tecnología se integra cada vez más a la búsqueda.</p><p>Después de la proyección, conversarán:</p><ul><li><strong>Luz Janeth Forero</strong>, directora de la UBPD</li><li><a href="/team/luis-fondebrider/">Luis Fondebrider</a>, cofundador del Equipo Argentino de Antropología Forense (EAAF), nominado al Premio Nobel de la Paz, y exjefe de la Unidad Forense del CICR</li><li><strong>Prof. Philippa Webb</strong>, al frente del Oxford Institute of Technology and Justice</li></ul><p>Reflexionarán sobre el trabajo de la UBPD, lo que aporta la ciencia forense a la búsqueda de personas desaparecidas y cómo la tecnología puede ampliar el acceso a la justicia, fortalecer la rendición de cuentas y hacer avanzar el derecho internacional en la era digital. Al final habrá un brindis.</p><ul><li>🗓 Jueves 26 de noviembre de 2026, 17:30–19:30 (hora del Reino Unido)</li><li>📍 Presencial en la Blavatnik School of Government, Oxford · también en línea</li><li>🎟 Gratuito y abierto al público · requiere registro</li></ul><div class="partner-logos"><img class="pl-tall" src="/images/logo_FOUND_pin.png" alt="FOUND"><img class="pl-wide" src="/images/logos/ubpd.png" alt="Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)"><img class="pl-tall" src="/images/logos/oxford_colombian_society.png" alt="Oxford Colombian Society"><img src="/images/logos/blavatnik_school_of_government.png" alt="Blavatnik School of Government, University of Oxford"><img src="/images/logos/frontier_tech_hub.png" alt="Frontier Tech Hub"></div><p><a class="register-btn" href="https://www.bsg.ox.ac.uk/events/when-words-become-search" target="_blank" rel="noopener noreferrer">Regístrate aquí ↗</a></p>'
  }
},
{
  id: 'cnb-second-training',
  date: '2026-09-15',
  image: '/images/cnb_second_training_2026.jpg',
  logoBanner: false,
  featured: true,
  category: 'funding',
  en: {
    badge: 'Training',
    title: 'Second round of training to officials of Mexico’s National Search Commission',
    body: '<p>FOUND and <strong>LABCO</strong> have delivered the second round of training to officials of <strong>Mexico’s National Search Commission (CNB)</strong>, this time with a new group of officials.</p><p>Building on the first round in April, the training covered the two platforms developed by <strong>CentroGeo</strong>, FOUND’s implementing partner, and adopted by the CNB as part of its official toolkit:</p><ul><li><strong>Global Index Mapper</strong>, which applies spectral indices to satellite and drone imagery to identify anomalies and substances associated with clandestine graves, including the day they appeared.</li><li><strong>Espacio Clandestino</strong>, which uses machine learning to identify sites of forensic interest, drawing on patterns from clandestine graves documented to date.</li></ul><p>With each new cohort, more of the people responsible for searching across Mexico can bring these tools into their daily work, as we continue shaping workshops to scale to Mexican states along with user guides and video tutorials.</p>'
  },
  es: {
    badge: 'Capacitación',
    title: 'Segunda ronda de capacitación a personal de la Comisión Nacional de Búsqueda de México',
    body: '<p>FOUND y <strong>LABCO</strong> impartieron la segunda ronda de capacitación al personal de la <strong>Comisión Nacional de Búsqueda (CNB)</strong> de México, esta vez con un nuevo grupo de funcionarias y funcionarios.</p><p>Como continuación de la primera ronda de abril, la capacitación abarcó las dos plataformas desarrolladas por <strong>CentroGeo</strong>, socio implementador de FOUND, y adoptadas por la CNB como parte de su caja de herramientas oficial:</p><ul><li><strong>Global Index Mapper</strong>, que aplica índices espectrales a imágenes satelitales y de dron para identificar anomalías y sustancias asociadas a fosas clandestinas, incluido el día en que aparecieron.</li><li><strong>Espacio Clandestino</strong>, que usa aprendizaje automático para identificar sitios de interés forense, a partir de los patrones de fosas clandestinas documentadas hasta la fecha.</li></ul><p>Con cada nueva generación, más personas responsables de la búsqueda en México pueden incorporar estas herramientas a su trabajo diario, mientras seguimos diseñando talleres para escalar hacia los estados del país, junto con guías de usuario y tutoriales en video.</p>'
  }
},
{
  id: 'guillermina-bear-donation-2026',
  date: '2026-09-01',
  image: '/images/tree_of_hope_bear_2026.jpg',
  logoBanner: false,
  featured: true,
  category: 'partnership',
  en: {
    badge: 'Donation',
    title: 'Guillermina Camacho donates to FOUND a bear made from the clothing of her son, Jorge Alberto Salinas Camacho',
    body: '<p><strong>Guillermina Camacho</strong>, a buscadora in Zacatecas and a member of FOUND’s Advisory Board, has donated to FOUND a bear made from the clothing of her son, <strong>Jorge Alberto Salinas Camacho</strong>, who disappeared in Zacatecas, Mexico, nine years ago.</p><img src="/images/guillermina_bear_2026.jpg" alt="Guillermina Camacho embracing the bear made from her son’s clothing" loading="lazy"><p>It will also form part of a permanent exhibition at the <strong>University of Bath</strong>.</p><blockquote><p>“The bears, made from clothing of our disappeared treasures, are the embrace we need to give our sons and daughters when we miss them, the one their absence will not let us give. It is a hug of love across the distance.”</p></blockquote><p>Thank you, Guillermina.</p>'
  },
  es: {
    badge: 'Donación',
    title: 'Guillermina Camacho dona a FOUND un osito hecho con la ropa de su hijo, Jorge Alberto Salinas Camacho',
    body: '<p><strong>Guillermina Camacho</strong>, buscadora en Zacatecas e integrante del Consejo Asesor de FOUND, donó a FOUND un osito hecho con la ropa de su hijo, <strong>Jorge Alberto Salinas Camacho</strong>, desaparecido en Zacatecas, México, hace nueve años.</p><img src="/images/guillermina_bear_2026.jpg" alt="Guillermina Camacho abrazando el osito hecho con la ropa de su hijo" loading="lazy"><p>También formará parte de una exposición permanente en la <strong>Universidad de Bath</strong>.</p><blockquote><p>“Los osos, hechos con la ropa de nuestros tesoros desaparecidos, son el abrazo que necesitamos darles a nuestros hijos e hijas cuando los extrañamos, el que su ausencia no nos deja darles. Es un abrazo de amor a la distancia.”</p></blockquote><p>Gracias, Guillermina.</p>'
  }
},
{
  id: 'tree-of-hope-oxford-2026',
  date: '2026-08-30',
  image: '/images/tree_of_hope_oxford_2026.jpg',
  video: '/images/tree_of_hope_oxford_2026',
  logoBanner: false,
  featured: true,
  category: 'partnership',
  en: {
    badge: 'Event',
    title: 'A Tree of Hope in Oxford for the International Day of the Victims of Enforced Disappearances',
    body: '<p>We built a <strong>Tree of Hope</strong> in Oxford on the <strong>International Day of the Victims of Enforced Disappearances</strong>.</p><p><strong>Elizabeth Santander</strong>, a buscadora from Colombia, joined us to share her testimony.</p><img src="/images/tree_of_hope_testimony_2026.jpg" alt="Elizabeth Santander sharing her testimony while holding a framed collage about her disappeared loved one" loading="lazy"><p>Searching mothers from Zacatecas and Jalisco, Mexico, sent us their own words for the day. They should have the floor:</p><blockquote><p>“The bears, made from clothing of our disappeared treasures, are the embrace we need to give our sons and daughters when we miss them, the one their absence will not let us give. It is a hug of love across the distance.”</p></blockquote><blockquote><p>“The embroidered hoops are memories of the past in the present: the dream of becoming a doctor, cut short; the books he loved to read; the pet he always looked after. Stitching them was painful. My heart suffered with every stitch.”</p></blockquote><blockquote><p>“This tree of hope is a breath for our aching soul. It is a way of producing memory, of bringing them to the present, so that society understands they are disappeared but not forgotten, and that we are still searching for them. They are not figures. They are people with faces and names, who lost their freedom and their dreams, and who have families who miss them.”</p></blockquote><img src="/images/tree_of_hope_heart_2026.jpg" alt="Embroidered heart reading “¡Tu Familia te Busca!” hanging in the Tree of Hope" loading="lazy"><p>Organised by FOUND with the Oxford Mexican Society, the Oxford Colombian Society, the Oxford Latin American Society and the Oxford Latin American Graduate Network.</p>'
  },
  es: {
    badge: 'Evento',
    title: 'Un Árbol de la Esperanza en Oxford por el Día Internacional de las Víctimas de Desapariciones Forzadas',
    body: '<p>Construimos un <strong>Árbol de la Esperanza</strong> en Oxford en el <strong>Día Internacional de las Víctimas de Desapariciones Forzadas</strong>.</p><p><strong>Elizabeth Santander</strong>, buscadora de Colombia, nos acompañó para compartir su testimonio.</p><img src="/images/tree_of_hope_testimony_2026.jpg" alt="Elizabeth Santander comparte su testimonio sosteniendo un collage enmarcado sobre su ser querido desaparecido" loading="lazy"><p>Madres buscadoras de Zacatecas y Jalisco, México, nos enviaron sus propias palabras para este día. A ellas les corresponde la palabra:</p><blockquote><p>“Los osos, hechos con la ropa de nuestros tesoros desaparecidos, son el abrazo que necesitamos darles a nuestros hijos e hijas cuando los extrañamos, el que su ausencia no nos deja darles. Es un abrazo de amor a la distancia.”</p></blockquote><blockquote><p>“Los bastidores bordados son recuerdos del pasado en el presente: el sueño de ser médico, truncado; los libros que le encantaba leer; la mascota que siempre cuidaba. Bordarlos fue doloroso. Mi corazón sufrió con cada puntada.”</p></blockquote><blockquote><p>“Este árbol de la esperanza es un respiro para nuestra alma adolorida. Es una forma de producir memoria, de traerlos al presente, para que la sociedad entienda que están desaparecidos pero no olvidados, y que los seguimos buscando. No son cifras. Son personas con rostro y nombre, que perdieron su libertad y sus sueños, y que tienen familias que las extrañan.”</p></blockquote><img src="/images/tree_of_hope_heart_2026.jpg" alt="Corazón bordado con la frase “¡Tu Familia te Busca!” colgado en el Árbol de la Esperanza" loading="lazy"><p>Organizado por FOUND junto con la Oxford Mexican Society, la Oxford Colombian Society, la Oxford Latin American Society y la Oxford Latin American Graduate Network.</p>'
  }
},
{
  id: 'jalisco-ml-finding-2026',
  date: '2026-07-22',
  image: '/images/jalisco_finding_2026.jpg',
  video: '/images/jalisco_finding_2026',
  logoBanner: false,
  featured: true,
  category: 'field',
  en: {
    badge: 'Field search',
    title: 'Machine learning contributes to finding two persons in Jalisco, Mexico',
    body: '<p>With the contribution of machine learning, we found two persons in <strong>Jalisco, Mexico</strong>, on <strong>22 July 2026</strong>.</p><p><strong>This search did not require families to point out where to search.</strong> For years their knowledge, their time and their exposure to risk have carried a burden that belongs to the State.</p><p><strong>Espacio Clandestino</strong>, the machine learning platform developed by <strong>CentroGeo</strong>, FOUND’s implementer, proposed several search polygons (sites of forensic interest). The two explored that day held human remains. The platform works alongside the territorial aptitude model (<em>aptitud territorial</em>) developed by the <strong>Jalisco Search Commission (COBUPEJ)</strong>. Together, they read the territory through three converging landscapes:</p><ul><li><strong>The anthropogenic landscape</strong> analyses the human transformations that can favour concealment.</li><li><strong>The clandestine landscape</strong> takes in the spatial logic of those seeking to conceal: access, relative privacy, low visibility and the material conditions needed to disturb the ground. It is complemented by geoprocesses built from official records, road networks, distances, gradients, land cover and histories of violence. The model does not transfer these layers mechanically: it tests them against the contextual, criminal, victimological and operational information of each case.</li><li><strong>The geogenic landscape</strong> takes in the natural conditions that bear on excavation, concealment and the preservation of traces.</li></ul><p>Together they shrink the surface to be searched and make it possible to explain why a given area was prioritised.</p><img src="/images/jalisco_espacio_clandestino_2026.jpg" alt="Espacio Clandestino showing search polygons in red over a satellite image of the site, with the masks applied" loading="lazy"><p class="video-caption"><em>Espacio Clandestino: the search polygons proposed by machine learning (in red), after applying masks for distance to clandestine graves, terrain slope, soil pH and vegetation growth (GNDVI).</em></p><img src="/images/jalisco_drone_multispectral_2026.jpg" alt="Multispectral drone image of the site in false colour: vegetation in green, disturbed ground in magenta" loading="lazy"><p class="video-caption"><em>Multispectral drone image of the site: the anomaly that led to the finding shows in red and orange, between the vegetation and the bare or disturbed ground (magenta).</em></p><p>The experimental search and the recovery were carried out in the field by the FOUND team together with the Jalisco Search Commission and the National Guard. One person has been identified so far and will return to their family.</p>'
  },
  es: {
    badge: 'Búsqueda en campo',
    title: 'Aprendizaje automático contribuye a encontrar a dos personas en Jalisco, México',
    body: '<p>Con la contribución de aprendizaje automático, encontramos a dos personas en <strong>Jalisco, México</strong>, el <strong>22 de julio de 2026</strong>.</p><p><strong>Esta búsqueda no requirió que las familias señalaran dónde buscar.</strong> Durante años, su conocimiento, su tiempo y su exposición al riesgo han cargado con un peso que le corresponde al Estado.</p><p><strong>Espacio Clandestino</strong>, la plataforma de aprendizaje automático desarrollada por <strong>CentroGeo</strong>, socio implementador de FOUND, propuso varios polígonos de búsqueda (sitios de interés forense). Los dos que se exploraron ese día contenían restos humanos. La plataforma funciona junto con el modelo de aptitud territorial desarrollado por la <strong>Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ)</strong>. Juntos, leen el territorio a través de tres paisajes que convergen:</p><ul><li><strong>El paisaje antropogénico</strong> analiza las transformaciones humanas que pueden favorecer el ocultamiento.</li><li><strong>El paisaje clandestino</strong> incorpora la lógica espacial de quienes buscan ocultar: accesos, privacidad relativa, baja visibilidad y las condiciones materiales necesarias para remover el suelo. Se complementa con geoprocesos construidos a partir de registros oficiales, redes viales, distancias, pendientes, cobertura del suelo e historiales de violencia. El modelo no traslada estas capas de forma mecánica: las contrasta con la información contextual, criminal, victimológica y operativa de cada caso.</li><li><strong>El paisaje geogénico</strong> incorpora las condiciones naturales que inciden en la excavación, el ocultamiento y la conservación de los indicios.</li></ul><p>En conjunto, reducen la superficie por buscar y permiten explicar por qué se priorizó una zona determinada.</p><img src="/images/jalisco_espacio_clandestino_2026.jpg" alt="Espacio Clandestino muestra polígonos de búsqueda en rojo sobre una imagen satelital del sitio, con las máscaras aplicadas" loading="lazy"><p class="video-caption"><em>Espacio Clandestino: los polígonos de búsqueda propuestos por el aprendizaje automático (en rojo), tras aplicar máscaras de distancia a fosas clandestinas, pendiente del terreno, pH del suelo y crecimiento de la vegetación (GNDVI).</em></p><img src="/images/jalisco_drone_multispectral_2026.jpg" alt="Imagen multiespectral de dron del sitio en falso color: vegetación en verde, suelo removido en magenta" loading="lazy"><p class="video-caption"><em>Imagen multiespectral de dron del sitio: la anomalía que llevó al hallazgo se ve rojo y naranja entre la vegetación y el suelo desnudo o removido, magenta.</em></p><p>La búsqueda experimental y la recuperación las realizaron en campo el equipo de FOUND, junto con la Comisión de Búsqueda de Personas del Estado de Jalisco y la Guardia Nacional. Hasta ahora se ha identificado a una persona, que volverá con su familia.</p>'
  }
},
{
  id: 'aiforgood-itu-2026',
  date: '2026-07-09',
  image: '/images/aiforgood_geneva_2026.jpg',
  link: 'https://aiforgood.itu.int/event/130000-missing-how-ai-is-helping-identify-disappeared-persons-in-mexico/',
  featured: true,
  category: 'partnership',
  en: {
    badge: 'Event',
    title: '130,000 Missing: FOUND at the AI for Good Global Summit in Geneva',
    body: '<p><strong>130,000 Missing: How AI Is Helping Identify Disappeared Persons in Mexico.</strong></p><p>On <strong>9 July 2026</strong>, as part of the <strong>AI for Good Global Summit</strong> in Geneva, FOUND co-founder and co-director <strong>Miguel Moctezuma</strong> joined <strong>Angel Serrano</strong> (Data and Technology Coordinator, LAB-CO) and <strong>Thomas Favennec</strong> (Co-Founder and Executive Director, LAB-CO) to discuss how artificial intelligence is helping identify the more than 130,000 people reported missing in Mexico.</p><p>The session brought together technology, forensic science, and the lived experience of searching families to explore how AI tools are being applied to one of the world’s most severe crises of enforced disappearance.</p><ul><li>🗓 Thursday 9 July 2026</li><li>📍 AI for Good Global Summit, Geneva</li></ul><p><a href="https://aiforgood.itu.int/event/130000-missing-how-ai-is-helping-identify-disappeared-persons-in-mexico/" target="_blank" rel="noopener noreferrer">View the session on AI for Good ↗</a></p>'
  },
  es: {
    badge: 'Evento',
    title: '130,000 desaparecidos: FOUND en la Cumbre Mundial AI for Good en Ginebra',
    body: '<p><strong>130,000 desaparecidos: cómo la IA está ayudando a identificar a personas desaparecidas en México.</strong></p><p>El <strong>9 de julio de 2026</strong>, como parte de la <strong>Cumbre Mundial AI for Good</strong> en Ginebra, el cofundador y codirector de FOUND, <strong>Miguel Moctezuma</strong>, se unió a <strong>Angel Serrano</strong> (Coordinador de Datos y Tecnología, LAB-CO) y <strong>Thomas Favennec</strong> (Cofundador y Director Ejecutivo, LAB-CO) para conversar sobre cómo la inteligencia artificial está ayudando a identificar a las más de 130,000 personas reportadas como desaparecidas en México.</p><p>La sesión reunió tecnología, ciencia forense y el conocimiento vivido de las familias buscadoras para explorar cómo se están aplicando herramientas de IA a una de las crisis de desaparición forzada más graves del mundo.</p><ul><li>🗓 Jueves 9 de julio de 2026</li><li>📍 Cumbre Mundial AI for Good, Ginebra</li></ul><p><a href="https://aiforgood.itu.int/event/130000-missing-how-ai-is-helping-identify-disappeared-persons-in-mexico/" target="_blank" rel="noopener noreferrer">Ver la sesión en AI for Good ↗</a></p>'
  }
},
{
  id: 'found-identia-oxford-event',
  date: '2026-06-19',
  image:'https://raw.githubusercontent.com/FOUND-project/found-project.github.io/eacdc8082a25251fa6f305e06b98b0f721e2857b/images/Esp_BSG_June26.jpeg',
  logoBanner: false,
  fullImage: true,
  link: 'https://www.bsg.ox.ac.uk/events/found-and-identia',
  featured: true,
  category: 'partnership',
  en: {
    badge: 'Event',
    title: 'Can AI help us find and identify our disappeared? FOUND and identIA at the University of Oxford',
    body: '<p><strong>Can AI help us find and identify our disappeared?</strong></p><p>In Mexico and Colombia, more than <strong>250,000 people</strong> remain missing, leaving families trapped in grief and uncertainty. It is a crisis that touches millions. AI, remote sensing and soil science have the potential to accelerate results and transform how authorities search for and identify the disappeared.</p><p>But technology alone is not the answer. The families who search hold irreplaceable knowledge, and tools must be built with them. <strong>FOUND</strong> and <strong>identIA</strong> are grounded in that principle: co-producing knowledge with searching families, and keeping ethics at the centre of how technologies enter sensitive fields and are embedded in government.</p><p>On <strong>26 June</strong>, FOUND and identIA come together at the <strong>Blavatnik School of Government, University of Oxford</strong>, to share their results to date in Mexico and Colombia.</p><ul><li>🗓 Friday 26 June 2026, 14:00–15:00 (UK)</li><li>📍 In person at the Blavatnik School of Government · also online</li><li>🎟 Free and open to the public</li></ul><p><a href="https://www.bsg.ox.ac.uk/events/found-and-identia" target="_blank" rel="noopener noreferrer">Watch it here ↗</a></p>'
  },
  es: {
    badge: 'Evento',
    title: '¿Puede la IA ayudarnos a encontrar e identificar a nuestras personas desaparecidas? FOUND e identIA en la Universidad de Oxford',
    body: '<p><strong>¿Puede la IA ayudarnos a encontrar e identificar a nuestras personas desaparecidas?</strong></p><p>En México y Colombia, más de <strong>250,000 personas</strong> continúan desaparecidas, dejando a las familias atrapadas en el duelo y la incertidumbre. Es una crisis que toca a millones. La IA, la percepción remota y la ciencia del suelo tienen el potencial de acelerar resultados y transformar la forma en que las autoridades buscan e identifican a las personas desaparecidas.</p><p>Pero la tecnología por sí sola no es la respuesta. Las familias que buscan poseen un conocimiento irremplazable, y las herramientas deben construirse con ellas. <strong>FOUND</strong> e <strong>identIA</strong> se sostienen en ese principio: coproducir conocimiento con las familias buscadoras, y mantener la ética en el centro de cómo las tecnologías entran en campos sensibles y se incorporan a los gobiernos.</p><p>El <strong>26 de junio</strong>, FOUND e identIA se reúnen en la <strong>Blavatnik School of Government de la Universidad de Oxford</strong> para compartir sus resultados a la fecha en México y Colombia.</p><ul><li>🗓 Viernes 26 de junio de 2026, 14:00–15:00 (Reino Unido)</li><li>📍 Presencial en la Blavatnik School of Government · también en línea</li><li>🎟 Gratuito y abierto al público</li></ul><p><a href="https://www.bsg.ox.ac.uk/events/found-and-identia" target="_blank" rel="noopener noreferrer">Míralo aquí ↗</a></p>'
  }
},
{
  id: 'ethics-buscadoras-oxford-2026',
  date: '2026-06-01',
  image: '/images/ethics_buscadoras_oxford_2026.jpg',
  logoBanner: false,
  featured: true,
  category: 'partnership',
  en: {
    badge: 'Event',
    title: 'Ethics in their own words (videos)',
    body: '<p>Care as a research topic, a methodology and a practice, and what makes an encounter with a searching family feel like care rather than extraction.</p><p>These videos were part of a keynote at the <strong>Schwarzman Centre for the Humanities, University of Oxford</strong>, at the invitation of FOUND and the <strong>Oxford Latin American Graduate Network</strong>. June 2026.</p><div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/OyoscaPt_Gk?playsinline=1&rel=0" title="Maestra Guille, University of Oxford, June 2026" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div><p class="video-caption"><strong>Maestra Guille (Guillermina Camacho)</strong>, search collective <em>Siguiendo tu Rastro con Amor</em> (“Following Your Trail with Love”). México</p><div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/H3Xs7lxLQnw?playsinline=1&rel=0" title="Yolanda Melo, University of Oxford, June 2026" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div><p class="video-caption"><strong>Yolanda Melo</strong>, search collective “Fundación Yovany Quevedo: Lazos de Vida”. Colombia</p>'
  },
  es: {
    badge: 'Evento',
    title: 'Ética en sus propias palabras (videos)',
    body: '<p>El cuidado como tema de investigación, como metodología y como práctica, y qué hace que un encuentro con una familia buscadora se sienta como cuidado y no como extracción.</p><p>Estos videos formaron parte de una conferencia magistral en el <strong>Schwarzman Centre for the Humanities, Universidad de Oxford</strong>, por invitación de FOUND y de la <strong>Oxford Latin American Graduate Network</strong>. Junio de 2026.</p><div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/OyoscaPt_Gk?playsinline=1&rel=0" title="Maestra Guille, University of Oxford, June 2026" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div><p class="video-caption"><strong>Maestra Guille (Guillermina Camacho)</strong>, colectivo de búsqueda <em>Siguiendo tu Rastro con Amor</em>. México</p><div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/H3Xs7lxLQnw?playsinline=1&rel=0" title="Yolanda Melo, University of Oxford, June 2026" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div><p class="video-caption"><strong>Yolanda Melo</strong>, colectivo de búsqueda “Fundación Yovany Quevedo: Lazos de Vida”. Colombia</p>'
  }
},
{
  id: 'cnb-first-training',
  date: '2026-04-15',
  image: 'https://github.com/FOUND-project/found-project.github.io/blob/eef1d014b946530cf97009db1836ca88a43f25e1/images/1%20CNB%20Training%20by%20CentroGeo.jpeg?raw=true',
  logoBanner: false,
  link: 'https://www.linkedin.com/feed/update/urn:li:ugcPost:7464725884999073792',
  featured: true,
  category: 'funding',
  en: {
    badge: 'Training',
    title: 'FOUND delivers first round of training to 45 officials of Mexico’s National Search Commission',
    body: '<p>Following February’s MoU with <strong>Mexico’s National Search Commission (CNB)</strong>, we have completed the first round of training, delivered to <strong>45 CNB officials</strong>.</p><p><strong>CentroGeo</strong>, FOUND’s implementing partner, has developed two platforms that the CNB has now adopted as part of its official toolkit:</p><ul><li><strong>Global Index Mapper</strong> applies spectral indices to satellite and drone imagery to identify anomalies and substances associated with clandestine graves. It can detect not only the presence of anomalies, but the day they appeared.</li><li><strong>Espacio Clandestino</strong> uses machine learning to identify sites of forensic interest, drawing on patterns from clandestine graves documented to date.</li></ul><p>Global Index Mapper was tested in <strong>Colombia</strong> during our February knowledge exchange with the <em>Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)</em>, and successfully identified a site of forensic interest with the same precision documented across Mexican sites.</p><p>The second CNB cohort will take place in <strong>July</strong>, with the Commissioner herself participating. Together, we are shaping two streams of workshops to scale to Mexican states — one operational and one research-focused — along with user guides and video tutorials.</p><div class="li-embed"><iframe src="https://www.linkedin.com/embed/feed/update/urn:li:ugcPost:7464725884999073792?compact=1" height="399" width="504" frameborder="0" allowfullscreen="" title="Embedded post"></iframe></div><p><a href="https://www.linkedin.com/feed/update/urn:li:ugcPost:7464725884999073792" target="_blank" rel="noopener noreferrer">View the post on LinkedIn ↗</a></p>'
  },
  es: {
    badge: 'Capacitación',
    title: 'FOUND imparte la primera ronda de capacitación a 45 funcionarias y funcionarios de la Comisión Nacional de Búsqueda de México',
    body: '<p>Tras el convenio (MoU) firmado en febrero con la <strong>Comisión Nacional de Búsqueda (CNB)</strong> de México, completamos la primera ronda de capacitación, impartida a <strong>45 funcionarias y funcionarios de la CNB</strong>.</p><p><strong>CentroGeo</strong>, socio implementador de FOUND, ha desarrollado dos plataformas que la CNB ha adoptado como parte de su caja de herramientas oficial:</p><ul><li><strong>Global Index Mapper</strong> aplica índices espectrales a imágenes satelitales y de dron para identificar anomalías y sustancias asociadas a fosas clandestinas. No solo detecta la presencia de anomalías, sino el día en que aparecieron.</li><li><strong>Espacio Clandestino</strong> usa aprendizaje automático para identificar sitios de interés forense, a partir de los patrones de fosas clandestinas documentadas hasta la fecha.</li></ul><p>Global Index Mapper se probó en <strong>Colombia</strong> durante nuestro intercambio de conocimiento de febrero con la <em>Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)</em>, e identificó con éxito un sitio de interés forense con la misma precisión documentada en los sitios mexicanos.</p><p>La segunda generación de la CNB se realizará en <strong>julio</strong>, con la participación de la propia Comisionada. Juntas y juntos estamos diseñando dos líneas de talleres para escalar hacia los estados de México — una operativa y otra centrada en investigación — junto con guías de usuario y tutoriales en video.</p><div class="li-embed"><iframe src="https://www.linkedin.com/embed/feed/update/urn:li:ugcPost:7464725884999073792?compact=1" height="399" width="504" frameborder="0" allowfullscreen="" title="Publicación incrustada"></iframe></div><p><a href="https://www.linkedin.com/feed/update/urn:li:ugcPost:7464725884999073792" target="_blank" rel="noopener noreferrer">Ver la publicación en LinkedIn ↗</a></p>'
  }
},
{
  id: 'colombia-ubpd-integration',
  date: '2026-02-16',
  image: 'https://github.com/FOUND-project/found-project.github.io/raw/c6e364287db0cf1e3afb28333b2c63f628212c8a/images/1772208968695.jpg?w=1200&h=630&fit=crop',
  link: 'https://www.linkedin.com/posts/miguelmoctezuma_updates-ugcPost-7439250842781831168-a57F?utm_source=share&utm_medium=member_desktop&rcm=ACoAAB_zGzMBBxcSdtDzNCGsySXIVWQmE2nBr-E',
  featured: true,
  category: 'field',
  en: {
    badge: 'Collaboration',
    title: 'FOUND integrates Global Index Mapper platform with Colombia\'s Search Unit (UBPD)',
    body: '<p>We travelled to Colombia to work alongside the <strong>Search Unit (UBPD)</strong> team. The agency will now have full control of FOUND tools and the ability to incorporate new layers and settings.</p><p>The platforms, built by our core member <strong>CentroGeo</strong>, enable two critical capabilities:</p><p><strong>[1] Locating clandestine sites</strong> by cross-referencing AI, institutional data, and field evidence from our experimental sites in Mexico, narrowing where authorities need to search.</p><p><strong>[2] Detecting clandestine graves</strong> through spectral indices and satellite and drone imagery, reading the environmental traces left behind.</p><p>We have now integrated satellite imagery going back to the early 1980s. What drones cannot see today, satellites might have recorded. This approach has already proven effective in two cases, demonstrating the power of historical data in locating missing persons.</p><figure style="margin: 1.5em 0; text-align: center;"><img src="https://github.com/FOUND-project/found-project.github.io/raw/9d3b508af5c500046a0806cc047ff9a1b06dd5ab/images/IMG_20260217_165004.jpg?w=800" alt="FOUND team collaboration with Colombia UBPD" style="max-width: 100%; height: auto; border-radius: 8px; margin: 0.5em 0;"/></figure><figure style="margin: 1.5em 0; text-align: center;"><img src="https://github.com/FOUND-project/found-project.github.io/raw/9d3b508af5c500046a0806cc047ff9a1b06dd5ab/images/IMG_20260217_172823.jpg?w=800" alt="UBPD platform integration demonstration" style="max-width: 100%; height: auto; border-radius: 8px; margin: 0.5em 0;"/></figure><p><a href="https://www.linkedin.com/posts/miguelmoctezuma_updates-ugcPost-7439250842781831168-a57F?utm_source=share&utm_medium=member_desktop&rcm=ACoAAB_zGzMBBxcSdtDzNCGsySXIVWQmE2nBr-E" target="_blank" rel="noopener noreferrer">Read the full post on LinkedIn →</a></p>'
  },
  es: {
    badge: 'Colaboración',
    title: 'FOUND integra la plataforma Global Index Mapper con la Unidad de Búsqueda (UBPD) de Colombia',
    body: '<p>Viajamos a Colombia para trabajar junto al equipo de la <strong>Unidad de Búsqueda (UBPD)</strong>. La agencia ahora tendrá control total de las herramientas de FOUND y la capacidad de incorporar nuevas capas y configuraciones.</p><p>Las plataformas, construidas por nuestro miembro principal <strong>CentroGeo</strong>, habilitan dos capacidades críticas:</p><p><strong>[1] Localizar sitios clandestinos</strong> mediante la referencia cruzada de IA, datos institucionales y evidencia de campo de nuestros sitios experimentales en México, reduciendo dónde las autoridades necesitan buscar.</p><p><strong>[2] Detectar fosas clandestinas</strong> a través de índices espectrales e imágenes satelitales y de drones, leyendo los rastros ambientales dejados atrás.</p><p>Ahora hemos integrado imágenes satelitales desde principios de los años 1980. Lo que los drones no pueden ver hoy, los satélites podrían haber grabado. Este enfoque ya ha demostrado ser efectivo en dos casos, demostrando el poder de los datos históricos en la localización de personas desaparecidas.</p><figure style="margin: 1.5em 0; text-align: center;"><img src="https://github.com/FOUND-project/found-project.github.io/raw/9d3b508af5c500046a0806cc047ff9a1b06dd5ab/images/IMG_20260217_165004.jpg?w=800" alt="Colaboración del equipo FOUND con UBPD de Colombia" style="max-width: 100%; height: auto; border-radius: 8px; margin: 0.5em 0;"/></figure><figure style="margin: 1.5em 0; text-align: center;"><img src="https://github.com/FOUND-project/found-project.github.io/raw/9d3b508af5c500046a0806cc047ff9a1b06dd5ab/images/IMG_20260217_172823.jpg?w=800" alt="Demostración de integración de plataforma UBPD" style="max-width: 100%; height: auto; border-radius: 8px; margin: 0.5em 0;"/></figure><p><a href="https://www.linkedin.com/posts/miguelmoctezuma_updates-ugcPost-7439250842781831168-a57F?utm_source=share&utm_medium=member_desktop&rcm=ACoAAB_zGzMBBxcSdtDzNCGsySXIVWQmE2nBr-E" target="_blank" rel="noopener noreferrer">Leer la publicación completa en LinkedIn →</a></p>'
  }
},
        {
          id: 'cnb-agreement',
          date: '2026-03-23',
          image: 'https://github.com/FOUND-project/found-project.github.io/blob/8859fa47dfbaaabd7722b5849fe9bcfc62b2474f/images/firma%20Convenio%20CNB.jpg?raw=true',
          link: 'https://www.linkedin.com/posts/frontier-tech-hub_la-firma-del-acuerdo-entre-la-comisi%C3%B3n-nacional-activity-7444632239109332992-KOCM?utm_source=social_share_send&utm_medium=member_desktop_web&rcm=ACoAAB_zGzMBBxcSdtDzNCGsySXIVWQmE2nBr-E',
          featured: true,
          category: 'partnership',
          en: { badge: 'Partnership', title: 'FOUND signs agreement with Mexico\'s National Search Commission', body: '<p>FOUND has signed a landmark agreement with Mexico\'s <strong>National Search Commission</strong>, marking a significant step towards strengthening national search capacities.</p><p>Through this collaboration, authorities across the country will be trained in the use of FOUND\'s platforms to support the location of <strong>clandestine graves</strong> and the identification of <strong>substances linked to disappearances</strong>.</p><p>The training will integrate the use of <strong>satellite imagery</strong>, <strong>drone-based data collection</strong>, and <strong>artificial intelligence</strong>, combining cutting-edge technology with the knowledge of search communities.</p><p>This agreement represents a move towards institutionalising advanced search methodologies and scaling their impact nationwide.</p><p><a href="https://www.linkedin.com/posts/frontier-tech-hub_la-firma-del-acuerdo-entre-la-comisi%C3%B3n-nacional-activity-7444632239109332992-KOCM?utm_source=social_share_send&utm_medium=member_desktop_web&rcm=ACoAAB_zGzMBBxcSdtDzNCGsySXIVWQmE2nBr-E" target="_blank" rel="noopener noreferrer">Read the full post on LinkedIn →</a></p>' },
          es: { badge: 'Alianza', title: 'FOUND firma convenio con la Comisión Nacional de Búsqueda de México', body: '<p>FOUND firmó un convenio histórico con la <strong>Comisión Nacional de Búsqueda</strong>, marcando un paso clave para fortalecer las capacidades de búsqueda a nivel nacional.</p><p>A través de esta colaboración, autoridades en todo el país serán capacitadas en el uso de las plataformas de FOUND para apoyar la localización de <strong>fosas clandestinas</strong> y la identificación de <strong>sustancias vinculadas a desapariciones</strong>.</p><p>La capacitación integrará el uso de <strong>imágenes satelitales</strong>, <strong>recolección de datos mediante drones</strong> y <strong>inteligencia artificial</strong>, combinando tecnología de frontera con el conocimiento de las comunidades de búsqueda.</p><p>Este acuerdo representa un avance hacia la institucionalización de metodologías avanzadas de búsqueda y la ampliación de su impacto a nivel nacional.</p><p><a href="https://www.linkedin.com/posts/frontier-tech-hub_la-firma-del-acuerdo-entre-la-comisi%C3%B3n-nacional-activity-7444632239109332992-KOCM?utm_source=social_share_send&utm_medium=member_desktop_web&rcm=ACoAAB_zGzMBBxcSdtDzNCGsySXIVWQmE2nBr-E" target="_blank" rel="noopener noreferrer">Leer la publicación completa en LinkedIn →</a></p>' }
        },
        {
          id: 'mariela-award',
          date: '2026-01-15',
          image: 'https://github.com/FOUND-project/found-project.github.io/blob/f1d0e85892b4ab9e24779fdbc7ba7db2020a6679/images/Mariela_award.jpg?raw=true',
          link: 'https://www.linkedin.com/posts/found-project_mexico-colombian-activity-7405294966266044416-2-bh',
          featured: true,
          category: 'award',
          en: { badge: 'Award', title: 'FOUND\'s pioneer wins the UK FCDO\'s Sir Nicholas Browne Policy and Expertise Award', body: '<p>We are proud to share that <strong>Mariela Garfias</strong> has been awarded the <strong>Sir Nicholas Browne Policy and Expertise Award</strong>, a UK FCDO award recognising excellence in delivering policy objectives, selected from more than 200 nominations.</p><p>Mariela is FOUND\'s FCDO pioneer and one of the people most responsible for the project\'s impact.</p><p>Through FOUND, and with the support of incredible partners, we have located <strong>27 people</strong> who were victims of disappearance in Mexico, allowing families to move towards answers and a form of closure. Our work is now being embedded with local and national authorities, and has expanded to collaboration with the <strong>Colombian Search Unit</strong> and the Executive Office of the <strong>UN Secretary-General</strong>.</p><p>In her acceptance speech, Mariela shared words that capture the spirit of FOUND: "From my decomposed body, flowers shall grow, and I am in them. That is eternity." — Edvard Munch.</p><p>When searching for clandestine graves using technologies, nature often bears witness — through subtle changes in soil and vegetation. Memory persists. Our responsibility is to find it.</p><p>Mariela thanked those who carry this work with us: the British Embassy in Mexico City, our mentor <strong>Martin Johnston</strong>, the Frontier Tech Hub team, and above all the searching mothers, whose knowledge and strength remain our compass.</p><p><a href="https://www.linkedin.com/posts/found-project_mexico-colombian-activity-7405294966266044416-2-bh" target="_blank" rel="noopener noreferrer">Read the full post on LinkedIn ↗</a></p>' },
          es: { badge: 'Reconocimiento', title: 'La pioneer de FOUND recibe el Premio Sir Nicholas Browne de Política y Pericia del FCDO británico', body: '<p>Nos enorgullece compartir que <strong>Mariela Garfias</strong> ha recibido el <strong>Premio Sir Nicholas Browne de Política y Pericia</strong>, un reconocimiento del FCDO británico a la excelencia en la implementación de objetivos de política, seleccionado entre más de 200 nominaciones.</p><p>Mariela es la pionera de FOUND dentro del FCDO y una de las personas más responsables del impacto del proyecto.</p><p>A través de FOUND, y con el apoyo de aliadas y aliados extraordinarios, hemos localizado a <strong>27 personas</strong> víctimas de desaparición en México, permitiendo que sus familias avancen hacia respuestas y alguna forma de cierre. Nuestro trabajo se está incorporando a autoridades locales y nacionales, y se ha ampliado a una colaboración con la <strong>Unidad de Búsqueda de Personas dadas por Desaparecidas de Colombia</strong> y con la Oficina Ejecutiva del <strong>Secretario General de la ONU</strong>.</p><p>En su discurso de aceptación, Mariela compartió unas palabras que capturan el espíritu de FOUND: "De mi cuerpo descompuesto crecerán flores, y yo estoy en ellas. Eso es la eternidad". — Edvard Munch.</p><p>Al buscar fosas clandestinas con tecnologías, la naturaleza suele dar testimonio — a través de cambios sutiles en el suelo y la vegetación. La memoria persiste. Nuestra responsabilidad es encontrarla.</p><p>Mariela agradeció a quienes sostienen este trabajo con nosotras y nosotros: la Embajada Británica en Ciudad de México, nuestro mentor <strong>Martin Johnston</strong>, el equipo de Frontier Tech Hub y, sobre todo, las madres buscadoras, cuyo conocimiento y fuerza siguen siendo nuestra brújula.</p><p><a href="https://www.linkedin.com/posts/found-project_mexico-colombian-activity-7405294966266044416-2-bh" target="_blank" rel="noopener noreferrer">Leer la publicación completa en LinkedIn ↗</a></p>' }
        },
        {
          id: 'ubpd-visit',
          date: '2025-11-20',
          image: null,
          link: null,
          featured: false,
          category: 'field',
          en: { badge: 'Field visit', title: 'Second visit of Colombia\'s Search Unit for Missing Persons (UBPD) to FOUND\'s experimental sites in Jalisco', body: '<p>We are deeply grateful to <strong>CVM Cyber</strong> and <strong>Ciaran Martin</strong> for their generous support in making this visit possible.</p><p>We welcomed <strong>Héctor Javier Gómez</strong>, geophysicist from Colombia\'s <em>Unidad de Búsqueda de Personas Dadas por Desaparecidas (UBPD)</em>, for a joint field deployment to FOUND\'s experimental sites in Jalisco.</p><p>This visit focused on the gathering and processing of drone-based hyperspectral imagery across all five of FOUND\'s experimental sites — marking only the second time this cutting-edge technology has been used in Mexico for humanitarian purposes.</p><p>It follows the October 2025 visit by <strong>Dr Julián Arias</strong>, Director of Prospection, Recovery and Identification at UBPD, which formally launched our collaboration on search and identification methodologies.</p><p>During this second visit, the UBPD offered key technical recommendations to enhance FOUND\'s detection strategies for clandestine graves. The collaboration will continue in January 2026, when the FOUND team will visit UBPD\'s team in Colombia to exchange experiences and integrate UBPD methodologies across FOUND\'s partner states in Mexico.</p>' },
          es: { badge: 'Visita de campo', title: 'Segunda visita de la Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD) de Colombia a los sitios experimentales de FOUND en Jalisco', body: '<p>Agradecemos profundamente a <strong>CVM Cyber</strong> y a <strong>Ciaran Martin</strong> por su apoyo para hacer posible esta visita.</p><p>Recibimos a <strong>Héctor Javier Gómez</strong>, geofísico de la <em>Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)</em> de Colombia, para un despliegue conjunto en los sitios experimentales de FOUND en Jalisco.</p><p>La visita se centró en la obtención y el procesamiento de imágenes hiperespectrales mediante dron en los cinco sitios experimentales de FOUND — apenas la segunda vez que esta tecnología se utiliza en México con fines humanitarios.</p><p>Se trata de la continuación de la visita de octubre de 2025 de <strong>el Dr. Julián Arias</strong>, Director de Prospección, Recuperación e Identificación de la UBPD, que marcó el inicio formal de nuestra colaboración en metodologías de búsqueda e identificación.</p><p>Durante esta segunda visita, la UBPD compartió recomendaciones técnicas clave para reforzar las estrategias de FOUND para detectar fosas clandestinas. La colaboración continuará en enero de 2026, cuando el equipo de FOUND visitará a la UBPD en Colombia para intercambiar experiencias e integrar sus metodologías en los estados aliados de FOUND en México.</p>' }
        },
        {
          id: 'guardian-article',
          date: '2025-11-19',
          image: 'https://github.com/FOUND-project/found-project.github.io/blob/master/images/Found_theGuardian.jpeg?raw=true',
          link: 'https://www.theguardian.com/global-development/2025/nov/19/dead-pigs-grieving-mothers-missing-people-mexico-mexican-cartel-victims',
          featured: false,
          category: 'media',
          en: { badge: 'Media', title: 'FOUND in The Guardian', body: '<p>This piece is the result of more than six months of email conversations, WhatsApp messages, and the journalist\'s in-person visit to our experimental sites in Jalisco, Mexico.</p><p>We are deeply grateful for the care, depth, and commitment brought to this story after months spent listening to families, researchers, and officials.</p><p><a href="https://www.theguardian.com/global-development/2025/nov/19/dead-pigs-grieving-mothers-missing-people-mexico-mexican-cartel-victims" target="_blank" rel="noopener noreferrer">Read the article in The Guardian ↗</a></p>' },
          es: { badge: 'Medios', title: 'FOUND en The Guardian', body: '<p>Este reportaje es el resultado de más de seis meses de correos electrónicos, mensajes de WhatsApp y la visita en terreno de la periodista a nuestros sitios experimentales en Jalisco, México.</p><p>Agradecemos profundamente el cuidado, la profundidad y el compromiso con el que se trabajó esta historia, tras meses escuchando a familias, personas investigadoras y autoridades.</p><p><a href="https://www.theguardian.com/global-development/2025/nov/19/dead-pigs-grieving-mothers-missing-people-mexico-mexican-cartel-victims" target="_blank" rel="noopener noreferrer">Leer el reportaje en The Guardian ↗</a></p>' }
        },
        {
          id: 'ubpd-first-visit',
          date: '2025-10-01',
          image: null,
          link: null,
          featured: false,
          category: 'field',
          en: { badge: 'Field visit', title: 'Colombia\'s Search Unit (UBPD) visits FOUND\'s experimental sites', body: '<p><strong>Dr Julián Arias</strong>, Director of Prospection, Recovery and Identification at Colombia\'s <em>Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)</em>, visited our experimental fields to explore how some of our methodologies could be adapted to the Colombian case.</p><p>There was particular interest in our <strong>spectral indices platform</strong> and in the use of <strong>satellite imagery</strong> to identify anomalies associated with clandestine graves.</p><p>The visit formally launched our collaboration with the UBPD on search and identification methodologies.</p>' },
          es: { badge: 'Visita de campo', title: 'La Unidad de Búsqueda (UBPD) de Colombia visita los sitios experimentales de FOUND', body: '<p>El <strong>Dr. Julián Arias</strong>, Director de Prospección, Recuperación e Identificación de la <em>Unidad de Búsqueda de Personas dadas por Desaparecidas (UBPD)</em> de Colombia, visitó nuestros campos experimentales para explorar cómo algunas de nuestras metodologías podrían adaptarse al caso colombiano.</p><p>Hubo un interés particular en nuestra <strong>plataforma de índices espectrales</strong> y en el uso de <strong>imágenes satelitales</strong> para identificar anomalías asociadas a fosas clandestinas.</p><p>La visita marcó el inicio formal de nuestra colaboración con la UBPD en metodologías de búsqueda e identificación.</p>' }
        },
        {
          id: 'international-media',
          date: '2025-07-29',
          image: null,
          link: null,
          featured: false,
          category: 'coverage',
          en: { badge: 'Coverage', title: 'FOUND featured by Associated Press, The Independent, LA Times, VICE, and NBC', body: '<ul><li><strong>Associated Press:</strong> <a href="https://apnews.com/article/mexico-cartels-disappeared-technology-pigs-9e0fec063c7365c9b1dc4d2262313f86" target="_blank" rel="noopener noreferrer">Why are scientists dressing pigs in clothes and burying them in Mexico?</a></li><li><strong>The Independent:</strong> <a href="https://www.independent.co.uk/news/world/americas/mexico-pigs-tools-drug-cartel-b2797915.html" target="_blank" rel="noopener noreferrer">How pigs could help find missing Mexican drug cartel victims</a></li><li><strong>LA Times:</strong> <a href="https://www.latimes.com/science/story/2025-07-29/why-are-scientists-dressing-pigs-in-clothes-and-burying-them-in-mexico" target="_blank" rel="noopener noreferrer">Why are scientists dressing pigs in clothes and burying them in Mexico?</a></li><li><strong>VICE:</strong> <a href="https://www.vice.com/en/article/mexico-is-using-pigs-drones-and-lasers-to-find-drug-cartel-victims/" target="_blank" rel="noopener noreferrer">Mexico Is Using Pigs, Drones, and Lasers to Find Drug Cartel Victims</a></li><li><strong>NBC:</strong> <a href="https://www.nbcnews.com/news/amp/rcna221791" target="_blank" rel="noopener noreferrer">Clothed pigs are buried in Mexico as scientists use them in search of the missing</a></li></ul>' },
          es: { badge: 'Cobertura', title: 'FOUND en Associated Press, The Independent, LA Times, VICE y NBC', body: '<ul><li><strong>Associated Press:</strong> <a href="https://apnews.com/article/mexico-cartels-disappeared-technology-pigs-9e0fec063c7365c9b1dc4d2262313f86" target="_blank" rel="noopener noreferrer">Why are scientists dressing pigs in clothes and burying them in Mexico?</a></li><li><strong>The Independent:</strong> <a href="https://www.independent.co.uk/news/world/americas/mexico-pigs-tools-drug-cartel-b2797915.html" target="_blank" rel="noopener noreferrer">How pigs could help find missing Mexican drug cartel victims</a></li><li><strong>LA Times:</strong> <a href="https://www.latimes.com/science/story/2025-07-29/why-are-scientists-dressing-pigs-in-clothes-and-burying-them-in-mexico" target="_blank" rel="noopener noreferrer">Why are scientists dressing pigs in clothes and burying them in Mexico?</a></li><li><strong>VICE:</strong> <a href="https://www.vice.com/en/article/mexico-is-using-pigs-drones-and-lasers-to-find-drug-cartel-victims/" target="_blank" rel="noopener noreferrer">Mexico Is Using Pigs, Drones, and Lasers to Find Drug Cartel Victims</a></li><li><strong>NBC:</strong> <a href="https://www.nbcnews.com/news/amp/rcna221791" target="_blank" rel="noopener noreferrer">Clothed pigs are buried in Mexico as scientists use them in search of the missing</a></li></ul>' }
        },
        {
          id: 'oxford-disappearance-of-worlds',
          date: '2025-06-01',
          image: '/images/oxford_disappearance_of_worlds_2025.jpg',
          link: 'https://artsfestivaloxford.org/events/chantal-meza-the-disappearance-of-worlds/',
          featured: true,
          category: 'partnership',
          en: { badge: 'Event', title: 'FOUND and Indira Navarro at Oxford\'s "Disappearance of Worlds" exhibition', body: '<p>In <strong>June 2025</strong>, FOUND and <strong>Indira Navarro</strong> took part in <strong>"Disappearance of Worlds"</strong>, an exhibition by artist Chantal Meza at the <strong>University of Oxford</strong>, presented as part of the Oxford Festival of the Arts.</p><p>The exhibition paired Meza\'s work with dialogues on disappearance, bringing together art, research, and the testimony of searching families to confront the scale of Mexico\'s missing persons crisis.</p><p><strong>Presented with:</strong></p><ul><li>University of Oxford</li><li>ICRC</li><li>Pembroke College JCR Art Collection</li><li>Oxford Festival of the Arts</li><li>Centre for the Study of Violence, University of Bath</li><li>FrontierTech</li><li>Violence &amp; Transitional Justice Lab, University of Notre Dame</li><li>Human Rights Program, Universidad Iberoamericana</li></ul><p><a href="https://artsfestivaloxford.org/events/chantal-meza-the-disappearance-of-worlds/" target="_blank" rel="noopener noreferrer">View the exhibition on the Oxford Festival of the Arts ↗</a></p>' },
          es: { badge: 'Evento', title: 'FOUND e Indira Navarro en la exposición "Disappearance of Worlds" en Oxford', body: '<p>En <strong>junio de 2025</strong>, FOUND e <strong>Indira Navarro</strong> participaron en <strong>"Disappearance of Worlds"</strong>, una exposición de la artista Chantal Meza en la <strong>Universidad de Oxford</strong>, presentada como parte del Oxford Festival of the Arts.</p><p>La exposición combinó la obra de Meza con diálogos sobre la desaparición, reuniendo arte, investigación y el testimonio de las familias buscadoras para confrontar la magnitud de la crisis de personas desaparecidas en México.</p><p><strong>Presentada junto con:</strong></p><ul><li>Universidad de Oxford</li><li>CICR</li><li>Pembroke College JCR Art Collection</li><li>Oxford Festival of the Arts</li><li>Centre for the Study of Violence, Universidad de Bath</li><li>FrontierTech</li><li>Violence &amp; Transitional Justice Lab, Universidad de Notre Dame</li><li>Programa de Derechos Humanos, Universidad Iberoamericana</li></ul><p><a href="https://artsfestivaloxford.org/events/chantal-meza-the-disappearance-of-worlds/" target="_blank" rel="noopener noreferrer">Ver la exposición en Oxford Festival of the Arts ↗</a></p>' }
        },
        {
          id: 'fil-guadalajara-book-launch',
          date: '2024-12-01',
          image: '/images/fil_guadalajara_book_2024.jpg',
          link: 'https://jalisco.quadratin.com.mx/principal/presentan-interpretar-la-naturaleza-para-encontrar-a-quienes-nos-faltan/',
          featured: true,
          category: 'partnership',
          en: { badge: 'Event', title: 'FOUND presents its first book at the Guadalajara International Book Fair', body: '<p>In <strong>December 2024</strong>, FOUND presented its book <strong>"Interpretar la naturaleza para encontrar a quienes nos faltan, Volumen 1"</strong> (Interpreting Nature to Locate Those We Are Missing Vol. 1) at the <strong>Guadalajara International Book Fair (FIL)</strong>, the largest book fair in the Spanish-speaking world.</p><p>The presentation brought together members of the FOUND team to share how the project uses satellite imagery, drone-based sensing, and forensic science — developed alongside searching families — to locate clandestine graves in Mexico.</p><p><a href="https://jalisco.quadratin.com.mx/principal/presentan-interpretar-la-naturaleza-para-encontrar-a-quienes-nos-faltan/" target="_blank" rel="noopener noreferrer">Read the coverage on Quadratín Jalisco ↗</a></p>' },
          es: { badge: 'Evento', title: 'FOUND presenta su primer libro en la Feria Internacional del Libro de Guadalajara', body: '<p>En <strong>diciembre de 2024</strong>, FOUND presentó su libro <strong>"Interpretar la naturaleza para encontrar a quienes nos faltan, Volumen 1"</strong> en la <strong>Feria Internacional del Libro de Guadalajara (FIL)</strong>, la feria del libro más grande del mundo hispanohablante.</p><p>La presentación reunió a integrantes del equipo de FOUND para compartir cómo el proyecto utiliza imágenes satelitales, sensores montados en drones y ciencia forense — desarrollados junto con las familias buscadoras — para localizar fosas clandestinas en México.</p><p><a href="https://jalisco.quadratin.com.mx/principal/presentan-interpretar-la-naturaleza-para-encontrar-a-quienes-nos-faltan/" target="_blank" rel="noopener noreferrer">Lee la cobertura en Quadratín Jalisco ↗</a></p>' }
        }
      ];
      var UI = {
        en: { pill: 'News · Impact · Media', title: 'FOUND — News &amp; Updates', readMore: 'Read more', share: 'Share', slides: 'Slides', prev: 'Previous slide', next: 'Next slide' },
        es: { pill: 'Noticias · Impacto · Medios', title: 'FOUND — Noticias y Actualizaciones', readMore: 'Leer más', share: 'Compartir', slides: 'Láminas', prev: 'Lámina anterior', next: 'Lámina siguiente' }
      };
      var lang = 'en';
      var activeCardId = null;
      function fmtDate(d, l) { try { var date = new Date(d + 'T00:00:00'); return date.toLocaleDateString(l === 'en' ? 'en-US' : 'es-MX', { year:'numeric', month:'long' }); } catch(e) { return d; } }
      function loadInstagram() {
        if (window.instgrm && window.instgrm.Embeds) { window.instgrm.Embeds.process(); return; }
        if (document.getElementById('ig-embed-js')) return;
        var s = document.createElement('script');
        s.id = 'ig-embed-js'; s.async = true; s.src = 'https://www.instagram.com/embed.js';
        document.body.appendChild(s);
      }
      function cardById(id) { for (var i = 0; i < newsCards.length; i++) { if (newsCards[i].id === id) return newsCards[i]; } return null; }
      function setMeta(id, val) { var el = document.getElementById(id); if (el) el.setAttribute('content', val); }
      function badgeClass(cat) { var map = { award:'badge-award', media:'badge-media', field:'badge-field', funding:'badge-funding', coverage:'badge-coverage', partnership:'badge-field', training:'badge-funding' }; return map[cat] || 'badge-field'; }
      function bannerClass(cat) { var map = { award:'banner-award', media:'banner-media', field:'banner-field', funding:'banner-funding', coverage:'banner-coverage', partnership:'banner-field', training:'banner-funding' }; return map[cat] || 'banner-field'; }
      function renderGrid() {
        var grid = document.getElementById('news-grid');
        grid.innerHTML = '';
        var ui = UI[lang] || UI.en;
        newsCards.forEach(function(card) {
          var t = card[lang] || card.en;
          var article = document.createElement('article');
          article.className = 'news-card';
          article.setAttribute('role', 'button');
          article.setAttribute('tabindex', '0');
          article.setAttribute('aria-label', t.title);
          var bannerHtml;
          if (card.image && card.logoBanner) {
            bannerHtml = '<div class="card-banner logo-contain ' + bannerClass(card.category) + '"><img src="' + card.image + '" alt="" loading="lazy"></div>';
          } else if (card.video) {
            bannerHtml = '<div class="card-banner"><video poster="' + card.image + '" autoplay muted loop playsinline aria-hidden="true"><source src="' + card.video + '.webm" type="video/webm"><source src="' + card.video + '.mp4" type="video/mp4"></video></div>';
          } else if (card.image) {
            bannerHtml = '<div class="card-banner"><img src="' + card.image + '" alt="" loading="lazy"></div>';
          } else {
            bannerHtml = '<div class="card-banner no-photo ' + bannerClass(card.category) + '"><div class="card-banner-watermark"><img class="card-banner-logo" src="' + LOGO + '" alt=""><span class="card-banner-label">FOUND</span></div></div>';
          }
          article.innerHTML = bannerHtml + '<div class="card-body"><div class="card-meta"><span class="card-badge ' + badgeClass(card.category) + '">' + t.badge + '</span>' + (card.date ? '<span class="card-date">' + fmtDate(card.date, lang) + '</span>' : '') + '</div><span class="card-title">' + t.title + '</span><div class="card-cta"><span class="card-read-more">' + ui.readMore + '</span><span class="card-arrow"><svg viewBox="0 0 24 24"><polyline points="9 18 15 12 9 6"/></svg></span></div></div>';
          article.addEventListener('click', function() { openModal(card.id); });
          article.addEventListener('keydown', function(e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openModal(card.id); } });
          grid.appendChild(article);
        });
      }
      var overlay = document.getElementById('modal-overlay');
      var panel = document.getElementById('modal-panel');
      /* A card with "slides" (4:5 images) opens on a swipeable row with arrows */
      function setupSlides(hero) {
        var row = hero.querySelector('.modal-slides'), prev = hero.querySelector('.prev'), next = hero.querySelector('.next');
        var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        function at() { return row.clientWidth ? Math.round(row.scrollLeft / row.clientWidth) : 0; }
        function sync() { prev.disabled = at() === 0; next.disabled = at() >= row.children.length - 1; }
        function go(step) { row.scrollTo({ left: (at() + step) * row.clientWidth, behavior: calm ? 'auto' : 'smooth' }); }
        prev.addEventListener('click', function() { go(-1); });
        next.addEventListener('click', function() { go(1); });
        row.addEventListener('scroll', sync, { passive: true });
        row.scrollLeft = 0;
        sync();
      }
      function openModal(id) {
        var card = cardById(id);
        if (!card) return;
        activeCardId = id;
        var t = card[lang] || card.en;
        var ui = UI[lang] || UI.en;
        var hero = document.getElementById('modal-hero');
        if (card.image && card.logoBanner) {
          hero.className = 'modal-hero logo-contain ' + bannerClass(card.category);
          hero.innerHTML = '<img class="modal-hero-img" src="' + card.image + '" alt="' + t.title.replace(/<[^>]*>/g,'') + '">';
        } else if (card.slides) {
          hero.className = 'modal-hero slides';
          hero.innerHTML = '<div class="modal-slides" tabindex="0" role="group" aria-label="' + ui.slides + '">' + card.slides.map(function(src, i) { return '<img src="' + src + '" width="1080" height="1350" alt="' + t.slideAlts[i] + '">'; }).join('') + '</div><button type="button" class="slide-btn prev" aria-label="' + ui.prev + '"><svg viewBox="0 0 24 24"><polyline points="15 18 9 12 15 6"/></svg></button><button type="button" class="slide-btn next" aria-label="' + ui.next + '"><svg viewBox="0 0 24 24"><polyline points="9 18 15 12 9 6"/></svg></button>';
          setupSlides(hero);
        } else if (card.player) {
          hero.className = 'modal-hero full-image player';
          hero.innerHTML = '<video class="modal-player" controls preload="none" playsinline poster="' + (card.playerPoster || card.image) + '" aria-label="' + t.title.replace(/<[^>]*>/g,'') + '"><source src="' + card.player + '" type="video/mp4"></video>';
        } else if (card.video) {
          hero.className = 'modal-hero';
          hero.innerHTML = '<video class="modal-hero-img" poster="' + card.image + '" autoplay muted loop playsinline aria-label="' + t.title.replace(/<[^>]*>/g,'') + '"><source src="' + card.video + '.webm" type="video/webm"><source src="' + card.video + '.mp4" type="video/mp4"></video><img class="modal-img-wm" src="' + LOGO + '" alt="">';
        } else if (card.image) {
          hero.className = 'modal-hero' + (card.fullImage ? ' full-image' : '');
          hero.innerHTML = '<img class="modal-hero-img" src="' + card.image + '" alt="' + t.title.replace(/<[^>]*>/g,'') + '">' + (card.fullImage ? '' : '<img class="modal-img-wm" src="' + LOGO + '" alt="">');
        } else {
          hero.className = 'modal-hero';
          hero.innerHTML = '<div class="modal-hero-gradient ' + bannerClass(card.category) + '"><div class="modal-hero-wm"><img class="modal-hero-logo" src="' + LOGO + '" alt=""><span class="modal-hero-news-label">FOUND NEWS</span></div></div>';
        }
        var badge = document.getElementById('modal-badge');
        badge.className = 'modal-badge ' + badgeClass(card.category);
        badge.innerHTML = t.badge;
        document.getElementById('modal-date').textContent = card.date ? fmtDate(card.date, lang) : '';
        document.getElementById('modal-title-el').innerHTML = t.title;
        document.getElementById('modal-body').innerHTML = t.body;
        if (card.instagram) {
          var igUrl = 'https://www.instagram.com/p/' + card.instagram + '/';
          var igLabel = lang === 'es' ? 'Ver esta publicación en Instagram ↗' : 'View this post on Instagram ↗';
          document.getElementById('modal-body').insertAdjacentHTML('beforeend', '<div class="ig-embed"><blockquote class="instagram-media" data-instgrm-captioned data-instgrm-permalink="' + igUrl + '" data-instgrm-version="14"><a class="ig-fallback" href="' + igUrl + '" target="_blank" rel="noopener noreferrer">' + igLabel + '</a></blockquote></div>');
          loadInstagram();
        }
        document.getElementById('share-label').textContent = ui.share;
        var plainTitle = t.title.replace(/<[^>]*>/g,'');
        setMeta('og-title', plainTitle);
        setMeta('og-description', plainTitle);
        setMeta('og-image', (card.image && !card.logoBanner) ? card.image : LOGO);
        setMeta('og-url', BASE_URL + 'cards/' + id);
        setMeta('tw-title', plainTitle);
        setMeta('tw-description', plainTitle);
        setMeta('tw-image', (card.image && !card.logoBanner) ? card.image : LOGO);
        history.replaceState(null, '', '#' + id);
        overlay.classList.add('active');
        panel.scrollTop = 0;
        document.body.style.overflow = 'hidden';
        document.getElementById('modal-close').focus();
      }
      function closeModal() {
        panel.querySelectorAll('video').forEach(function(v) { try { v.pause(); } catch(e) {} });
        overlay.classList.remove('active');
        document.body.style.overflow = '';
        activeCardId = null;
        history.replaceState(null, '', window.location.pathname);
      }
      document.getElementById('modal-close').addEventListener('click', closeModal);
      overlay.addEventListener('click', function(e) { if (e.target === overlay) closeModal(); });
      document.addEventListener('keydown', function(e) { if (e.key === 'Escape' && overlay.classList.contains('active')) closeModal(); });
      document.getElementById('btn-copy').addEventListener('click', function() {
        var url = BASE_URL + 'cards/' + (activeCardId || '');
        var btn = document.getElementById('btn-copy');
        var tip = document.getElementById('copy-tooltip');
        if (navigator.clipboard) {
          navigator.clipboard.writeText(url).then(function() {
            btn.classList.add('copied');
            tip.classList.add('show');
            setTimeout(function() { btn.classList.remove('copied'); tip.classList.remove('show'); }, 2200);
          });
        } else {
          var ta = document.createElement('textarea');
          ta.value = url;
          document.body.appendChild(ta);
          ta.select();
          document.execCommand('copy');
          document.body.removeChild(ta);
          btn.classList.add('copied');
          tip.classList.add('show');
          setTimeout(function() { btn.classList.remove('copied'); tip.classList.remove('show'); }, 2200);
        }
      });
      function setLang(l) {
        lang = l;
        var ui = UI[l] || UI.en;
        document.getElementById('news-pill').textContent = ui.pill;
        document.getElementById('news-title').innerHTML = ui.title;
        document.documentElement.lang = l === 'es' ? 'es' : 'en';
        document.querySelectorAll('.lang-btn').forEach(function(btn) { btn.classList.toggle('active', btn.dataset.lang === l); });
        renderGrid();
        if (activeCardId && overlay.classList.contains('active')) openModal(activeCardId);
        try { localStorage.setItem('found-lang', l); } catch(e) {}
      }
      document.addEventListener('DOMContentLoaded', function() {
        var saved = null;
        try { saved = localStorage.getItem('found-lang') || localStorage.getItem('found-lang-news'); } catch(e) {}
        var init = (saved === 'es' || saved === 'en') ? saved : 'en';
        document.querySelectorAll('.lang-btn').forEach(function(btn) { btn.addEventListener('click', function() { setLang(btn.dataset.lang); }); });
        setLang(init);
        var hash = window.location.hash.replace('#', '');
        if (hash && cardById(hash)) { setTimeout(function() { openModal(hash); }, 280); }
      });
      window.addEventListener('hashchange', function() {
        var hash = window.location.hash.replace('#', '');
        if (hash && cardById(hash)) openModal(hash);
        else closeModal();
      });
    })();
  </script>
</body>
</html>
