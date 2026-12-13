---
layout: archive
title: "Publications"
permalink: /publications/
author_profile: false
---

<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FOUND — Publications</title>

  <style>
    :root {
      --primary-green: #1b4d3e;
      --primary-green-rgb: 27, 77, 62;
      --primary-green-dark: #0f3a26;
      --primary-green-light: #2d7a52;
      --primary-green-soft: #e8f5ef;
      --secondary-green: #4a8c73;
      --accent-green: #6bbf9a;
      --gold-accent: #d4af37;
      --white: #ffffff;
      --off-white: #fafdfa;
      --gray-50: #f8faf9;
      --gray-100: #f1f5f3;
      --gray-200: #e5ece8;
      --gray-700: #37423d;
      --gray-900: #121615;
      --shadow-sm: 0 2px 8px rgba(15, 41, 31, 0.08);
      --shadow-lg: 0 12px 32px rgba(15, 41, 31, 0.18);
      --transition-base: 250ms cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* make page full-width like News */
    .page, #main, .initial-content, .page__inner-wrap, .page__content, .archive {
      max-width: none !important;
      width: 100% !important;
    }

    /* ocultar el título por defecto del tema en esta página */
    .page__title {
      display: none !important;
    }

    /* nuevo título encima del logo, como en News */

    /* CONTENEDOR PRINCIPAL */
    .pub-shell {
      max-width: var(--shell-max);
      margin: 0 auto 4rem;
      padding: 0 var(--shell-pad);
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, system-ui, sans-serif;
      background: linear-gradient(135deg, var(--gray-50) 0%, var(--off-white) 100%);
      min-height: 100vh;
      position: relative;
      overflow-x: hidden;
    }

    .pub-shell::before {
      content: '';
      position: fixed;
      inset: 0;
      background:
        radial-gradient(circle at 10% 20%, rgba(var(--primary-green-rgb), 0.04) 0%, transparent 50%),
        radial-gradient(circle at 90% 80%, rgba(212, 175, 55, 0.03) 0%, transparent 50%);
      pointer-events: none;
      z-index: -1;
    }

    /* LANGUAGE TOGGLE */
    .lang-toggle {
      display: flex;
      justify-content: flex-end;
      gap: 0.5rem;
      margin-bottom: 2.5rem;
      padding-right: 1.75rem;
      position: relative;
    }

    .lang-btn {
      padding: 0.5rem 1.25rem;
      border: 1px solid var(--gray-200);
      background: var(--white);
      color: var(--gray-700);
      font-size: 0.875rem;
      font-weight: 600;
      border-radius: 9999px;
      cursor: pointer;
      transition: all var(--transition-base);
      letter-spacing: 0.05em;
      text-transform: uppercase;
    }

    .lang-btn:hover {
      background: var(--gray-100);
      transform: translateY(-1px);
      box-shadow: var(--shadow-sm);
    }

    .lang-btn.active {
      background: var(--primary-green);
      color: var(--white);
      border-color: var(--primary-green);
      box-shadow: var(--shadow-sm);
    }

    /* SECTION HEADERS */
    .pub-section {
      margin-bottom: 3.5rem;
      position: relative;
    }

    #books .pub-title, #highlights .pub-title { margin-top: 0; }
    .pub-section-header {
      display: flex;
      align-items: center;
      gap: 1rem;
      margin-bottom: 1.75rem;
    }

    .pub-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.35rem 1rem;
      border-radius: 9999px;
      border: 1px solid rgba(27, 77, 62, 0.3);
      background: rgba(27, 77, 62, 0.1);
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--primary-green);
      backdrop-filter: blur(8px);
    }

    .pub-pill::before {
      content: '';
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--primary-green);
    }

    .pub-title {
      font-size: clamp(1.75rem, 3vw, 2.25rem);
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--primary-green-dark);
      line-height: 1.2;
      position: relative;
      padding-bottom: 0.75rem;
    }

    .pub-title::after {
      content: '';
      position: absolute;
      bottom: 0;
      left: 0;
      width: 60px;
      height: 3px;
      background: linear-gradient(90deg, var(--primary-green) 0%, var(--accent-green) 100%);
      border-radius: 9999px;
    }

    /* GRID & CARDS */
    .pub-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(min(100%, 350px), 1fr));
      gap: 2rem;
    }

    .pub-card {
      background: var(--white);
      border-radius: 20px;
      padding: 1.75rem;
      border: 1px solid var(--gray-200);
      box-shadow: var(--shadow-sm);
      transition: all var(--transition-base);
      position: relative;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      height: 100%;
    }

    .pub-card::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 4px;
      z-index: 2;
      background: linear-gradient(90deg, var(--primary-green) 0%, var(--accent-green) 100%);
      transform: scaleX(0);
      transform-origin: left;
      transition: transform var(--transition-base);
    }

    /* image band: pulled out to the card edges, so the card reads as photo + text */
    .pub-thumb {
      margin: -1.75rem -1.75rem 1.25rem;
      height: 170px;
      overflow: hidden;
      position: relative;
      background: linear-gradient(135deg, var(--primary-green) 0%, var(--accent-green) 100%);
    }

    .pub-thumb img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform 600ms cubic-bezier(0.4, 0, 0.2, 1);
    }

    .pub-card:hover .pub-thumb img {
      transform: scale(1.06);
    }

    .pub-thumb::after {
      content: '';
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(11, 28, 22, 0) 55%, rgba(11, 28, 22, 0.4) 100%);
      pointer-events: none;
    }

    .pub-card:hover {
      transform: translateY(-6px);
      box-shadow: var(--shadow-lg);
      border-color: var(--primary-green-light);
    }

    .pub-card:hover::before {
      transform: scaleX(1);
    }

    .pub-card-featured {
      grid-column: 1 / -1;
      background: linear-gradient(135deg, rgba(232, 245, 239, 0.5) 0%, rgba(255, 255, 255, 0.9) 100%);
      border: 1px solid rgba(27, 77, 62, 0.15);
      position: relative;
    }

    .pub-card-featured::after {
      content: '';
      position: absolute;
      inset: -1px;
      background: linear-gradient(120deg, rgba(255, 255, 255, 0.45), transparent 40%, transparent 60%, rgba(212, 175, 55, 0.25));
      mix-blend-mode: soft-light;
      opacity: 0.9;
      pointer-events: none;
      border-radius: 20px;
    }

    .pub-card-inner {
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 2.5rem;
      align-items: start;
    }

    .pub-card-topline {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      margin-bottom: 1rem;
    }

    .pub-emoji {
      font-size: 1.5rem;
      filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.1));
    }

    .pub-badge {
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 0.375rem 0.875rem;
      border-radius: 9999px;
      border: 1px solid rgba(27, 77, 62, 0.25);
      background: rgba(27, 77, 62, 0.08);
      color: var(--primary-green);
      transition: all var(--transition-base);
    }

    .pub-card:hover .pub-badge {
      background: rgba(27, 77, 62, 0.12);
      transform: scale(1.05);
    }

    .pub-item-title {
      margin: 0 0 0.75rem;
      font-size: 1.125rem;
      font-weight: 700;
      line-height: 1.4;
      color: var(--gray-900);
    }

    .pub-item-title a {
      color: inherit;
      text-decoration: none;
      transition: color var(--transition-base);
      position: relative;
    }

    .pub-item-title a:hover {
      color: var(--primary-green);
    }

    .pub-meta {
      font-size: 0.875rem;
      color: var(--gray-700);
      margin: 0 0 1rem;
    }

    .pub-desc {
      font-size: 0.9375rem;
      color: var(--gray-700);
      line-height: 1.6;
      margin: 0.5rem 0 0;
    }

    /* MEDIA */
    .pub-card-media {
      position: relative;
      border-radius: 16px;
      overflow: hidden;
      box-shadow: var(--shadow-lg);
      border: 1px solid rgba(27, 77, 62, 0.1);
      background: var(--white);
      width: 380px;
      max-width: 100%;
      aspect-ratio: 1431 / 976;
      flex-shrink: 0;
    }

    .pub-card-media img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      display: block;
      transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .pub-card:hover .pub-card-media img {
      transform: scale(1.05);
    }

    /* small loading helper */
    .loading { opacity: 0; }

    @media (max-width:1024px){
      .pub-card-inner{
        grid-template-columns:1fr;
        gap:1.5rem;
      }
      .pub-card-media{
        width:100%;
        order:-1;
      }
    }

    @media (max-width:768px){
      .pub-shell{
        padding:0 var(--shell-pad) 3rem;
        margin-left:0;
      }
      .pub-grid{
        grid-template-columns:1fr;
      }
      .lang-toggle{
        justify-content:center;
        margin-bottom:2rem;
      }
    }

    @media (max-width:480px){
      .pub-title{font-size:1.5rem;}
    }

    /* ===== Volume 1 — index & chapter downloads ===== */
    /* one pill: white book band, green chapters band, white how-to-cite band */
    .bk-pill{border-radius:20px;overflow:hidden;border:1px solid rgba(27,77,62,.15);
      box-shadow:var(--shadow-lg);background:var(--white)}
    .bk-pill-book{border:0;border-radius:0;box-shadow:none;height:auto}
    .bk-pill-book:hover{transform:none;box-shadow:none;border-color:transparent}
    .bk-pill-book::after{border-radius:0}
    .bk-pill .bk-wrap{margin:0}
    .bk-pill .bk-bar,.bk-pill .bk-wrap[open] .bk-bar{border-radius:0}
    .bk-pill .bk-how{margin-top:0;border:0;border-top:1px solid var(--gray-200);border-radius:0;
      box-shadow:none}
    .bk-bar-meta{display:inline-flex;align-items:baseline;flex-wrap:wrap;gap:.3rem .55rem}
    .bk-bar-cta{color:var(--gold-accent);font-size:.82rem;font-weight:800;letter-spacing:.02em;
      text-decoration:underline;text-underline-offset:3px}
    /* the bar is the <summary> that opens the chapter list — works with no JS */
    .bk-wrap{margin:2.25rem 0 1.25rem}
    .bk-cover-click{cursor:pointer}
    .bk-cover-click:focus-visible{outline:2px solid var(--secondary-green);outline-offset:3px}
    .bk-bar{display:block;cursor:pointer;list-style:none;padding:.95rem 1.15rem;
      background:linear-gradient(135deg,var(--primary-green) 0%,var(--primary-green-dark) 100%);
      border-radius:14px;box-shadow:var(--shadow-sm);transition:box-shadow var(--transition-base)}
    .bk-bar::-webkit-details-marker{display:none}
    .bk-bar::marker{content:""}
    .bk-bar:hover{box-shadow:var(--shadow-lg)}
    .bk-bar:focus-visible{outline:2px solid var(--gold-accent);outline-offset:2px}
    .bk-wrap[open] .bk-bar{border-radius:14px 14px 0 0}
    .bk-bar-main{display:flex;flex-wrap:wrap;align-items:center;gap:.35rem 1rem}
    .bk-bar-title{color:var(--gold-accent);font-size:1.02rem;font-weight:800;letter-spacing:.01em}
    .bk-stats{color:#cfe3d6;font-size:.82rem;font-weight:600;letter-spacing:.02em}
    .bk-bar-chev{width:18px;height:18px;flex:0 0 18px;color:var(--gold-accent);margin-left:auto;
      transition:transform var(--transition-base)}
    .bk-wrap[open] .bk-bar-chev{transform:rotate(180deg)}
    .bk-bar-hint{display:block;margin-top:.4rem;color:#cfe3d6;font-size:.8rem;line-height:1.5;max-width:80ch}
    .bk-wrap-body{background:var(--gray-50);padding:1.25rem 1.15rem;animation:bkIn .22s ease}
    .bk-btn{display:inline-flex;align-items:center;gap:.4rem;padding:.5rem .9rem;border-radius:9px;
      font-size:.8rem;font-weight:700;letter-spacing:.01em;text-decoration:none;border:1px solid transparent;
      cursor:pointer;transition:all var(--transition-base);white-space:nowrap;font-family:inherit;line-height:1.2}
    .bk-btn svg{width:14px;height:14px;flex:0 0 14px}
    .archive a.bk-btn,.archive a.bk-btn:hover,
    .page__content a.bk-btn,.page__content a.bk-btn:hover{text-decoration:none}
    .bk-tools{display:none;flex-wrap:wrap;gap:.6rem;align-items:center;margin-bottom:1rem}
    .bk-js .bk-tools{display:flex}
    .bk-search-wrap{position:relative;flex:1 1 260px;max-width:420px}
    input[type="search"].bk-search{box-sizing:border-box}
    .bk-search{width:100%;padding:.58rem .8rem .58rem 2.1rem;border:1px solid var(--gray-200);border-radius:9px;
      font-size:.85rem;font-family:inherit;color:var(--gray-900);background:var(--white);
      transition:border-color var(--transition-base),box-shadow var(--transition-base)}
    .bk-search:focus{outline:none;border-color:var(--secondary-green);
      box-shadow:0 0 0 3px rgba(var(--primary-green-rgb),.12)}
    .bk-search-ico{position:absolute;left:.72rem;top:50%;transform:translateY(-50%);width:14px;height:14px;
      color:#9aa5a0;pointer-events:none}
    .bk-toggle-all{background:var(--white);border:1px solid var(--gray-200);color:var(--primary-green)}
    .bk-toggle-all:hover{background:var(--primary-green-soft);border-color:var(--secondary-green)}
    .bk-count{font-size:.78rem;color:#6b7280;margin-left:auto;font-weight:600}
    .bk-part{margin:1.5rem 0 .6rem;display:flex;align-items:center;gap:.7rem}
    .bk-part:first-of-type{margin-top:0}
    .bk-part-name{font-size:.72rem;font-weight:800;letter-spacing:.11em;text-transform:uppercase;
      color:var(--primary-green);white-space:nowrap}
    .bk-part-rule{flex:1;height:1px;background:linear-gradient(90deg,rgba(var(--primary-green-rgb),.28),rgba(var(--primary-green-rgb),0))}
    /* native <details> so the list works with no JS at all */
    .bk-ch{background:var(--white);border:1px solid var(--gray-200);border-radius:12px;margin-bottom:.5rem;
      overflow:hidden;transition:border-color var(--transition-base),box-shadow var(--transition-base)}
    .bk-ch:hover{border-color:rgba(var(--primary-green-rgb),.32);box-shadow:var(--shadow-sm)}
    .bk-ch[open]{border-color:rgba(var(--primary-green-rgb),.45);box-shadow:var(--shadow-sm)}
    .bk-ch-head{display:flex;align-items:flex-start;gap:.85rem;width:100%;padding:.85rem 1rem;
      text-align:left;cursor:pointer;font-family:inherit;list-style:none}
    .bk-ch-head::-webkit-details-marker{display:none}
    .bk-ch-head::marker{content:""}
    .bk-ch-head:focus-visible{outline:2px solid var(--secondary-green);outline-offset:-2px}
    .bk-num{flex:0 0 auto;min-width:2rem;height:2rem;display:grid;place-items:center;border-radius:8px;
      background:var(--primary-green-soft);color:var(--primary-green);font-size:.8rem;font-weight:800;
      font-variant-numeric:tabular-nums;transition:all var(--transition-base)}
    .bk-ch[open] .bk-num{background:var(--primary-green);color:var(--gold-accent)}
    .bk-ch-main{flex:1 1 auto;min-width:0}
    .bk-ch-title{display:block;font-size:.94rem;font-weight:700;line-height:1.4;color:var(--gray-900);
      margin-bottom:.2rem}
    .bk-ch-who{display:block;font-size:.78rem;line-height:1.45;color:#6b7280}
    .bk-ch-side{flex:0 0 auto;display:flex;align-items:center;gap:.7rem;padding-top:.25rem}
    .bk-ch-meta{font-size:.72rem;color:#8a938e;font-variant-numeric:tabular-nums;white-space:nowrap;text-align:right}
    .bk-ch-pages{display:block}
    .bk-ch-size{display:block}
    .bk-chev{width:16px;height:16px;color:var(--secondary-green);transition:transform var(--transition-base);flex:0 0 16px}
    .bk-ch[open] .bk-chev{transform:rotate(180deg)}
    .bk-ch-body{padding:0 1rem 1rem calc(1rem + 2rem + .85rem);border-top:1px solid var(--gray-100);
      animation:bkIn .22s ease}
    @keyframes bkIn{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
    .bk-alt{font-size:.82rem;line-height:1.5;color:#4b5563;font-style:italic;margin:.85rem 0 0}
    .bk-es .bk-alt{display:none}
    .bk-acts{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.9rem}
    .bk-btn-dl{background:var(--primary-green);color:#fff;border-color:var(--primary-green)}
    .bk-btn-dl:hover{background:var(--primary-green-dark);border-color:var(--primary-green-dark);transform:translateY(-1px)}
    .bk-btn-ghost{background:var(--white);color:var(--primary-green);border-color:var(--gray-200)}
    .bk-btn-ghost:hover{background:var(--primary-green-soft);border-color:var(--secondary-green)}
    .bk-cite{margin-top:.9rem;background:var(--gray-50);border:1px solid var(--gray-100);border-left:3px solid var(--gold-accent);
      border-radius:0 10px 10px 0;padding:.75rem .9rem}
    .bk-cite-label{display:flex;align-items:center;justify-content:space-between;gap:.75rem;
      font-size:.68rem;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:var(--primary-green);
      margin-bottom:.45rem}
    .bk-copy{display:none;background:var(--white);border:1px solid var(--gray-200);color:var(--primary-green);
      padding:.28rem .6rem;border-radius:7px;font-size:.68rem;font-weight:700;cursor:pointer;font-family:inherit;
      letter-spacing:.04em;transition:all var(--transition-base);white-space:nowrap}
    .bk-js .bk-copy{display:inline-block}
    .bk-copy:hover{background:var(--primary-green-soft);border-color:var(--secondary-green)}
    .bk-copy.is-done{background:var(--primary-green);color:#fff;border-color:var(--primary-green)}
    .bk-cite-text{margin:0;font-size:.78rem;line-height:1.6;color:var(--gray-700);word-break:break-word}
    .bk-empty{padding:2rem 1rem;text-align:center;color:#8a938e;font-size:.88rem}
    .bk-how{margin-top:1.8rem;background:var(--white);border:1px solid var(--gray-200);border-radius:14px;
      padding:1.2rem 1.3rem;box-shadow:var(--shadow-sm)}
    .bk-how-title{display:flex;align-items:center;gap:.55rem;font-size:1.02rem;font-weight:800;
      color:var(--gray-900);margin:0;cursor:pointer;list-style:none}
    .bk-how-title::-webkit-details-marker{display:none}
    .bk-how-title::marker{content:""}
    .bk-how-title:focus-visible{outline:2px solid var(--secondary-green);outline-offset:3px}
    .bk-how-title svg{width:17px;height:17px;color:var(--gold-accent);flex:0 0 17px}
    .bk-how-chev{margin-left:auto;color:var(--secondary-green);transition:transform var(--transition-base)}
    .bk-how[open] .bk-how-chev{transform:rotate(180deg)}
    .bk-how-grid{display:grid;gap:.75rem;margin-top:1rem;animation:bkIn .22s ease}
    .bk-how-item{background:var(--gray-50);border:1px solid var(--gray-100);border-left:3px solid var(--primary-green);
      border-radius:0 10px 10px 0;padding:.75rem .9rem}
    .bk-how-item .bk-cite-label{color:var(--primary-green)}
    @media (max-width:860px){
      .bk-ch-head{flex-wrap:wrap;gap:.6rem .75rem;padding:.8rem .85rem}
      .bk-ch-main{flex:1 1 0}
      .bk-ch-side{width:100%;justify-content:space-between;padding-top:0;padding-left:calc(2rem + .75rem)}
      .bk-ch-title{font-size:.9rem}
      .bk-ch-body{padding:0 .85rem .95rem .85rem}
      .bk-count{margin-left:0;width:100%}
      .bk-acts .bk-btn{flex:1 1 auto;justify-content:center}
      .bk-ch-meta{text-align:left}
      .bk-ch-pages,.bk-ch-size{display:inline}
      .bk-ch-size::before{content:'\00b7';margin:0 .4em}
    }
    /* Tablets: two columns, not one very wide one */
    @media (min-width:601px) and (max-width:768px){
      .pub-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
    }
    /* Phones: tighter sections and cards; the chevron no longer wraps under the bar text */
    @media (max-width:600px){
      .pub-shell{min-height:0;margin-bottom:0;padding-bottom:1.75rem}
      .pub-section{margin-bottom:2.2rem}
      .pub-section-header{margin-bottom:1.05rem}
      .pub-title{font-size:1.45rem}
      .pub-grid{gap:.9rem}
      .pub-card{padding:1.15rem 1.1rem 1.2rem;border-radius:16px}
      .pub-card:hover{transform:none}
      .pub-thumb{margin:-1.15rem -1.1rem 1rem;height:150px}
      .pub-card-inner{gap:1.1rem}
      .pub-card-topline{margin-bottom:.7rem}
      .pub-item-title{font-size:1.05rem;line-height:1.38;margin-bottom:.55rem}
      .pub-meta{margin-bottom:0}
      .pub-desc{margin-top:.75rem}
      .bk-bar{position:relative;padding:.9rem 2.7rem .9rem 1.1rem}
      .bk-bar-chev{position:absolute;right:1rem;top:1rem;margin:0}
      .bk-wrap-body{padding:1rem .85rem}
      .bk-how{padding:1rem 1.1rem}
    }
    /* ===== Volumes 2 and 3 (Dec 2026): flat square covers, stacked volumes ===== */
    .bk-vol + .bk-vol{margin-top:2.75rem}
    .bk-new{font-size:.7rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#8a6d12;
      background:rgba(212,175,55,.16);border:1px solid rgba(212,175,55,.45);border-radius:9999px;padding:.3rem .75rem}
    .bk-series-line{margin:-.25rem 0 .6rem;font-size:.82rem;font-weight:600;color:var(--secondary-green)}
    .pub-card-media.bk-cover-flat{aspect-ratio:1/1;width:330px;background:#fff}
    .pub-card-media.bk-cover-flat img,.pub-card-media.bk-cover-photo img{object-fit:contain}
    /* ===== Highlights: Fondebrider's prologue, the vol. 2 introduction, the vol. 3 prologue ===== */
    .hl-head{flex-wrap:wrap;gap:.4rem 1rem;align-items:baseline}
    .hl-lede{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.85rem;color:var(--secondary-green)}
    .hl-card{display:grid;grid-template-columns:200px minmax(0,1fr);gap:1.4rem;align-items:start;background:var(--white);
      border:1px solid var(--gray-200);border-radius:20px;padding:1.5rem;box-shadow:var(--shadow-sm)}
    .hl-card--lead{grid-template-columns:250px minmax(0,1fr);gap:2rem;padding:2rem;margin-bottom:1.5rem;
      background:linear-gradient(135deg,rgba(232,245,239,.65) 0%,#fff 70%);border-color:rgba(27,77,62,.18);box-shadow:var(--shadow-lg)}
    .hl-pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.5rem;align-items:start}
    .hl-cover{display:block;border-radius:10px;overflow:hidden;background:#fff;border:1px solid var(--gray-200);
      box-shadow:0 8px 22px rgba(15,41,31,.18);transition:transform var(--transition-base),box-shadow var(--transition-base)}
    .hl-cover:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(15,41,31,.24)}
    .hl-cover img{display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:contain}
    .hl-kicker{font-size:.72rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--primary-green);margin-bottom:.8rem}
    .archive .hl-kicker a,.archive .hl-kicker a:hover{color:var(--primary-green);text-decoration:none;border-bottom:1px solid rgba(var(--primary-green-rgb),.35)}
    .hl-section blockquote.hl-quote{margin:0 0 1rem;padding:.1rem 0 .1rem 1.1rem;border-left:3px solid var(--gold-accent);font-style:normal;color:var(--primary-green-dark)}
    .hl-section blockquote.hl-quote::before{content:none}
    .hl-section .hl-quote p{margin:0;font-family:Georgia,'Times New Roman',serif;font-size:1.12rem;line-height:1.5}
    .hl-section .hl-card--lead .hl-quote p{font-size:clamp(1.25rem,2vw,1.6rem);line-height:1.42}
    .hl-section p.hl-by{margin:0 0 .9rem;display:flex;flex-direction:column;align-items:flex-start;gap:.15rem}
    .hl-name{font-weight:800;color:var(--gray-900);font-size:1rem}
    .archive a.hl-name{text-decoration:none;color:var(--gray-900);border-bottom:2px solid rgba(212,175,55,.6)}
    .archive a.hl-name:hover{color:var(--primary-green)}
    .hl-role{font-size:.82rem;color:#5f6b66;line-height:1.45}
    .hl-section p.hl-sub{margin:-.3rem 0 .9rem;font-size:.85rem;font-style:italic;color:#5f6b66}
    .hl-read,.hl-signers{margin:.2rem 0 .3rem;border-top:1px solid var(--gray-200)}
    .hl-read-sum,.hl-signers>summary{display:flex;align-items:center;gap:.5rem;cursor:pointer;list-style:none;
      padding:.7rem 0;font-size:.86rem;font-weight:800;color:var(--primary-green)}
    .hl-read-sum::-webkit-details-marker,.hl-signers>summary::-webkit-details-marker{display:none}
    .hl-read-sum::marker,.hl-signers>summary::marker{content:""}
    .hl-read-sum:focus-visible,.hl-signers>summary:focus-visible{outline:2px solid var(--secondary-green);outline-offset:2px}
    .hl-signers>summary{font-weight:700;color:#4b5563;font-size:.82rem}
    .hl-read[open] .bk-chev,.hl-signers[open] .bk-chev{transform:rotate(180deg)}
    .hl-signers ul{margin:0 0 .9rem;padding:0;list-style:none;display:grid;gap:.45rem;font-size:.8rem;line-height:1.4;animation:bkIn .22s ease}
    .hl-signers li{margin:0;padding-left:.75rem;border-left:2px solid var(--primary-green-soft)}
    .hl-signers li strong{display:block;color:var(--gray-900)}
    .hl-signers li span{color:#5f6b66}
    .hl-text{max-width:72ch;padding:.2rem 0 .6rem;animation:bkIn .22s ease}
    .hl-section .hl-text p{margin:0 0 .95rem;font-size:.95rem;line-height:1.72;color:var(--gray-700)}
    .hl-section .hl-text p.hl-note{font-size:.78rem;font-style:italic;color:#7a847f;border-top:1px dashed var(--gray-200);padding-top:.7rem}
    .hl-text[hidden]{display:none}
    .hl-card .bk-acts{margin-top:.6rem}
    @media (max-width:1100px){
      .hl-pair{grid-template-columns:1fr}
    }
    @media (max-width:1024px){
      .pub-card-media.bk-cover-flat,.pub-card-media.bk-cover-photo{width:min(100%,420px);margin:0 auto}
    }
    @media (max-width:700px){
      .hl-card,.hl-card--lead{grid-template-columns:1fr;gap:1rem;padding:1.15rem 1.1rem}
      .hl-cover{width:min(62%,240px)}
      .hl-section .hl-card--lead .hl-quote p{font-size:1.2rem}
      .hl-section .hl-text p{font-size:.92rem}
    }
  </style>
</head>

<body>

  <div class="pub-shell">


    <header class="found-header">
      <div class="lang-toggle" aria-label="Language selection">
        <button type="button" class="lang-btn active" data-lang="en">EN</button>
        <button type="button" class="lang-btn" data-lang="es">ES</button>
      </div>
      <div class="found-header-logo"><img class="found-logo-tile" src="/images/logo_FOUND_leaf.png" alt="FOUND"></div>
      <div class="found-header-divider"></div>
      <div class="found-header-body">
        <div class="found-header-eyebrow fx">FOUND<span class="fxb">{</span><span id="pub-header-pill">Research · Publications</span><span class="fxb">}</span></div>
        <h1 id="pub-header-title">Publications</h1>
      </div>
    </header>

    <!-- HIGHLIGHTS — volumes 2 and 3 -->
    <section class="pub-section hl-section bk-scope" id="highlights">
      <div class="pub-section-header hl-head">
        <h2 class="pub-title" data-en="Highlights" data-es="Destacados">Highlights</h2>
        <span class="hl-lede"><span class="fxb">{</span><span data-en="new · volumes 2 and 3" data-es="nuevo · volúmenes 2 y 3">new · volumes 2 and 3</span><span class="fxb">}</span></span>
      </div>

      <article class="hl-card hl-card--lead">
        <a class="hl-cover hl-cover--lead" href="#volume-2" aria-label="Volume 2"><img src="/images/libro-vol2-cover-web.jpg" alt="Cover of volume 2: Aptitud territorial para inhumación, paisajes de antes de la fosa" width="1000" height="1000" loading="lazy"></a>
        <div class="hl-body">
          <div class="hl-kicker"><span data-en="Prologue" data-es="Prólogo">Prologue</span> · <a href="#volume-2" data-en="Volume 2" data-es="Volumen 2">Volume 2</a></div>
          <blockquote class="hl-quote"><p data-en="“Nature can hold traces. Science can help interpret them. But the responsibility to search, identify and return remains an ethical and political obligation.”" data-es="«La naturaleza puede guardar rastros. La ciencia puede ayudar a interpretarlos. Pero la responsabilidad de buscar, identificar y restituir sigue siendo una obligación ética y política.»">“Nature can hold traces. Science can help interpret them. But the responsibility to search, identify and return remains an ethical and political obligation.”</p></blockquote>
          <p class="hl-by"><a class="hl-name" href="/team/luis-fondebrider/">Luis Fondebrider</a><span class="hl-role" data-en="Founder of the Argentine Forensic Anthropology Team (EAAF) · FOUND advisor" data-es="Fundador del Equipo Argentino de Antropología Forense (EAAF) · asesor de FOUND">Founder of the Argentine Forensic Anthropology Team (EAAF) · FOUND advisor</span></p>
        <details class="hl-read">
          <summary class="hl-read-sum"><span data-en="Read the full prologue" data-es="Leer el prólogo completo">Read the full prologue</span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></summary>
          <div class="hl-text" data-lang-block="en" lang="en">
            <p>Over more than four decades of work in forensic anthropology, I have learned that the search for disappeared persons can never be reduced to a technical operation. In Argentina, across Latin America, in settings shaped by authoritarian regimes, armed conflict, political violence, humanitarian disasters, forced migration and grave human rights violations… in every one of them the question has been painfully similar: where are those who were torn from their families, their communities and their history, and who was responsible for those acts.</p>
            <p>When, in 1984, we began working in what would later become the Argentine Forensic Anthropology Team (EAAF), we did so in a country trying to emerge from dictatorship and carrying an immense debt to thousands of families. The EAAF was born with the support of most of the human rights organisations, with a concrete and deeply human task: to investigate the fate of the people disappeared during the military dictatorship, to recover their remains, identify them and return them to their loved ones. At the same time, to provide scientific evidence to a justice system that, by 1985, was beginning to try those responsible for the crimes. That founding experience taught us that forensic science only has meaning when it is placed at the service of truth, of justice and of the victims.</p>
            <p>Over the years, that task extended to other territories and to other sorrows. The exhumation and identification of victims of the Argentine dictatorship, the location and identification of the remains of Ernesto “Che” Guevara in Bolivia, the expert reports on the death of Salvador Allende in Chile, the identification of the remains of Camilo Torres in Colombia, and work in countries marked by conflict, mass graves and crimes against humanity all confirmed an essential lesson: contexts change, but disappearance always produces an extreme form of violence. It does not only end a life or interrupt a biography; it also seeks to erase traces, prevent answers and prolong the suffering of those who search.</p>
            <p>Mexico holds a particularly significant place in that trajectory. There, the EAAF’s independent forensic work began in 2005, and it has had to confront profound crises: the femicides of Ciudad Juárez, the disappearance of the 43 student teachers of Ayotzinapa, the identification of disappeared migrants through the Border Project, the investigation of clandestine graves, and accompanying families and collectives who have had to learn to search in the face of inadequate institutional responses. In each of those cases, science has been neither a luxury nor a secondary tool. It has been a minimum condition for contesting weak official accounts, preserving evidence, building verifiable hypotheses and demanding investigations worthy of the name.</p>
            <p>But it must also be said clearly: very often the absence of answers is not explained only by a lack of technology, laboratories or specialists. The disappearance of people, and the subsequent failure to identify their bodies, are often shaped by a political management of inaction. Delay, institutional fragmentation, loss of evidence, lack of coordination and the normalisation of unidentified bodies are not mere bureaucratic accidents. They are expressions of a deeper problem: states that have not always built the capacities, the will and the mechanisms needed to respond seriously to victims.</p>
            <p>That is why this second volume of Interpretar la naturaleza para encontrar a quienes nos faltan (Interpreting Nature to Find Those We Are Missing) is especially important. It does not limit itself to presenting novel techniques or celebrating the use of new technologies. Its main contribution is something else: it proposes a rigorous, interdisciplinary and verifiable way of building knowledge to guide the search for disappeared persons. In a field where urgency can lead to improvisation, this book stakes its claim on method. And that is no small thing.</p>
            <p>Evidence does not speak for itself. Bodies, soils, vegetation, relief, moisture, chemical changes or anomalies detected by sensors do not hand over automatic truths. They require the right questions, interpretation, comparison, quality control and an honest understanding of margins of error. A badly applied technology can produce confusion; a weak hypothesis can consume valuable time; a hasty interpretation can raise painful expectations in families. That is why forensic science must be rigorous, but also humble.</p>
            <p>This book starts from a powerful intuition: nature can preserve traces of what others tried to hide. Soils can be altered, vegetation can respond, the landscape can record transformations, territorial patterns can suggest areas of higher probability, and geomorphological conditions can help explain why certain places are used to hide bodies. Yet interpreting nature does not mean giving it a voice of its own. It means building tools to read its signals with scientific prudence.</p>
            <p>One of the great strengths of this work is the creation of experimental sites. In search work it is not enough to adopt technologies because they look promising. They have to be tested, documented, compared, gotten wrong, corrected and measured again. Remote sensing, geophysics, chemical soil analysis, drone flights, vegetation indices, entomology, forensic botany, landscape studies and territorial suitability models can significantly expand search capacities, but only when they are integrated into validated methodologies and into teams able to discuss their results critically.</p>
            <p>The role of context analysis must also be highlighted. In the investigation of disappearances, context is neither a general introduction nor a narrative embellishment. It is a search tool. It makes it possible to recognise patterns, actors, routes, ways of concealment, land uses, conditions of access, dynamics of violence and relationships between events that, seen in isolation, might seem unconnected. When context analysis is combined with environmental, geospatial and forensic information, the search no longer depends only on chance findings and can be guided by stronger hypotheses.</p>
            <p>That combination has practical and ethical consequences. Every day of searching involves resources, risks, institutional time and an enormous emotional burden for families. Every point marked, every excavation and every result raises expectations. That is why reducing uncertainty is not only a technical advance; it is a form of respect. Searching better means taking better care of those who search, of the evidence, of the processes and of public trust.</p>
            <p>International experience shows that no single discipline can face the complexity of disappearance on its own. Anthropology, archaeology, genetics, geology, chemistry, biology, geography, criminalistics, law, geospatial technology and context analysis must be in dialogue with one another. Nor can a single institution do it alone. Universities, laboratories, public authorities, international organisations, independent teams are needed and, fundamentally, families recognised as rights holders and as bearers of information, memory and experience.</p>
            <p>In that sense, Interpretar la naturaleza para encontrar a quienes nos faltan makes a contribution that is both scientific and public. Scientific, because it documents procedures, experiments, compares and opens relevant methodological questions. Public, because it is part of a greater obligation: to strengthen the capacities of the state to search, identify and return. In a country with thousands of disappeared people and a persistent crisis of unidentified bodies, every technical improvement must be measured by its ability to bring concrete answers closer to families.</p>
            <p>This volume does not present technology as a magic solution. Nor does it romanticise science. It puts science in its rightful place: as a powerful tool, provided it is independent, verifiable, interdisciplinary and aware of its limits. Science can help refute inconsistent official accounts; it can guide searches; it can preserve evidence; it can identify remains; it can give names back. But to do so it must be accompanied by institutional will, traceability, transparency and a commitment to human rights.</p>
            <p>To search for disappeared persons is to confront an extreme form of violence and also an extreme form of uncertainty. Identifying and returning a person does not repair all the harm, but it breaks part of the silence. It allows a family to know. It allows a story to be named again. It allows a society to look directly at what someone wanted to hide.</p>
            <p>That is why I welcome the publication of this second volume. Because it is not content with describing the urgency of searching: it proposes concrete ways to do it better. It builds knowledge where before there might have been intuition. It orders questions where before there was dispersion. It brings disciplines together where before there were isolated efforts. And it reminds us of something fundamental: every scientific innovation in search only makes sense if it is directed towards a human purpose.</p>
            <p>Nature can hold traces. Science can help interpret them. But the responsibility to search, identify and return remains an ethical and political obligation. This book contributes precisely to that task: turning knowledge into a tool of dignity.</p>
            <p class="hl-note">English translation by FOUND. The published original is in Spanish: switch to ES above, or download the PDF.</p>
          </div>
          <div class="hl-text" data-lang-block="es" lang="es" hidden>
            <p>A lo largo de más de cuatro décadas de trabajo en antropología forense, he aprendido que la búsqueda de personas desaparecidas nunca puede reducirse a una operación técnica. En Argentina, en América Latina, en contextos atravesados por regímenes autoritarios, conflictos armados, violencia política, desastres humanitarios, migración forzada y graves violaciones a los derechos humanos… en todos esos escenarios, la pregunta ha sido siempre dolorosamente parecida: dónde están quienes fueron arrancados de sus familias, de sus comunidades y de su historia, y quienes fueron los responsables de tales actos.</p>
            <p>Cuando en 1984 comenzamos a trabajar en lo que después sería el Equipo Argentino de Antropología Forense (EAAF), lo hicimos en un país que intentaba salir de la dictadura y que cargaba con una deuda inmensa frente a miles de familias. El EAAF nació con el apoyo de la mayoría de los organismos defensores de los derechos humanos, con una tarea concreta y profundamente humana: investigar el destino de las personas desaparecidas durante la dictadura militar, recuperar sus restos, identificarlos y restituirlos a sus seres queridos. Al mismo tiempo, brindar pruebas científicas a la justicia que ya en 1985 comenzaba a juzgar a los responsables de los crímenes. Esa experiencia fundacional nos enseñó que la ciencia forense solo tiene sentido cuando se pone al servicio de la verdad, de la justicia y de las víctimas.</p>
            <p>Con los años, esa tarea se extendió a otros territorios y a otros dolores. La exhumación e identificación de víctimas de la dictadura argentina, la localización e identificación de los restos de Ernesto “Che” Guevara en Bolivia, los peritajes sobre la muerte de Salvador Allende en Chile, la identificación de los restos de Camilo Torres en Colombia y el trabajo en países marcados por conflictos, fosas comunes y crímenes de lesa humanidad confirmaron una lección esencial: los contextos cambian, pero la desaparición produce siempre una forma extrema de violencia. No solo elimina una vida o interrumpe una biografía; también intenta borrar rastros, impedir respuestas y prolongar el sufrimiento de quienes buscan.</p>
            <p>México ocupa un lugar especialmente significativo en esa trayectoria. Allí, el trabajo forense independiente del EAAF comenzó en el año 2005, y ha debido enfrentar crisis profundas: los feminicidios de Ciudad Juárez, la desaparición de los 43 estudiantes normalistas de Ayotzinapa, la identificación de personas migrantes desaparecidas a través del Proyecto Frontera, la investigación de fosas clandestinas y el acompañamiento a familias y colectivos que han tenido que aprender a buscar ante la insuficiencia de las respuestas institucionales. En cada uno de esos casos, la ciencia no ha sido un lujo ni una herramienta secundaria. Ha sido una condición mínima para disputar versiones oficiales débiles, preservar evidencia, construir hipótesis verificables y exigir investigaciones dignas.</p>
            <p>Pero también es necesario decirlo con claridad: muchas veces la ausencia de respuestas no se explica únicamente por falta de tecnología, falta de laboratorios o falta de especialistas. La desaparición de personas y la posterior falta de identificación de sus cuerpos suelen estar atravesadas por formas de administración política de la inacción. La demora, la fragmentación institucional, la pérdida de evidencia, la falta de coordinación y la normalización de cuerpos sin identificar no son simples accidentes burocráticos. Son expresiones de un problema más profundo: Estados que no siempre han construido las capacidades, la voluntad y los mecanismos necesarios para responder con seriedad a las víctimas.</p>
            <p>Por eso, este segundo volumen de Interpretar la naturaleza para encontrar a quienes nos faltan resulta especialmente importante. No se limita a presentar técnicas novedosas ni a celebrar el uso de nuevas tecnologías. Su principal aporte es otro: propone una forma rigurosa, interdisciplinaria y verificable de construir conocimiento para orientar la búsqueda de personas desaparecidas. En un campo donde la urgencia puede llevar a la improvisación, este libro apuesta por el método. Y eso no es menor.</p>
            <p>La evidencia no habla por sí sola. Los cuerpos, los suelos, la vegetación, el relieve, la humedad, las alteraciones químicas o las anomalías detectadas por sensores no entregan verdades automáticas. Requieren preguntas correctas, interpretación, comparación, control de calidad y una comprensión honesta de los márgenes de error. Una tecnología mal aplicada puede producir confusión; una hipótesis débil puede consumir tiempo valioso; una interpretación apresurada puede generar expectativas dolorosas en las familias. Por eso, la ciencia forense debe ser rigurosa, pero también humilde.</p>
            <p>Este libro parte de una intuición poderosa: la naturaleza puede conservar rastros de aquello que otros intentaron ocultar. Los suelos pueden modificarse, la vegetación puede responder, el paisaje puede registrar transformaciones, los patrones territoriales pueden sugerir zonas de mayor probabilidad y las condiciones geomorfológicas pueden ayudar a comprender por qué ciertos lugares son utilizados para ocultar cuerpos. Sin embargo, interpretar la naturaleza no significa atribuirle una voz propia. Significa construir herramientas para leer sus señales con prudencia científica.</p>
            <p>Uno de los mayores aciertos de esta obra es la creación de espacios de experimentación. En materia de búsqueda, no basta con adoptar tecnologías porque parecen prometedoras. Hay que probarlas, documentarlas, compararlas, equivocarse, corregir y volver a medir. La percepción remota, la geofísica, los análisis químicos de suelo, los vuelos con drones, los índices de vegetación, la entomología, la botánica forense, los paisajes y los modelos de aptitud territorial pueden ampliar de manera importante las capacidades de búsqueda, pero solo cuando son integrados a metodologías validadas y a equipos capaces de discutir críticamente sus resultados.</p>
            <p>También debe destacarse el papel del análisis de contexto. En la investigación de desapariciones, el contexto no es una introducción general ni un adorno narrativo. Es una herramienta de búsqueda. Permite reconocer patrones, actores, rutas, formas de ocultamiento, usos del territorio, condiciones de acceso, dinámicas de violencia y relaciones entre hechos que, vistos de manera aislada, podrían parecer inconexos. Cuando el análisis de contexto se articula con información ambiental, geoespacial y forense, la búsqueda deja de depender únicamente de hallazgos fortuitos y puede orientarse mediante hipótesis más sólidas.</p>
            <p>Esa articulación tiene consecuencias prácticas y éticas. Cada jornada de búsqueda implica recursos, riesgos, tiempo institucional y una enorme carga emocional para las familias. Cada punto señalado, cada excavación y cada resultado generan expectativas. Por eso, reducir la incertidumbre no es solo un avance técnico; es una forma de respeto. Buscar mejor significa cuidar mejor a quienes buscan, cuidar la evidencia, cuidar los procesos y cuidar la confianza pública.</p>
            <p>La experiencia internacional muestra que ninguna disciplina puede enfrentar por sí sola la complejidad de la desaparición. La antropología, la arqueología, la genética, la geología, la química, la biología, la geografía, la criminalística, el derecho, la tecnología geoespacial y el análisis de contexto deben dialogar entre sí. Tampoco puede hacerlo una institución aislada. Se necesitan universidades, laboratorios, autoridades públicas, organismos internacionales, equipos independientes y, de manera fundamental, familias reconocidas como sujetos de derechos y portadoras de información, memoria y experiencia.</p>
            <p>En ese sentido, Interpretar la naturaleza para encontrar a quienes nos faltan ofrece una contribución científica y pública. Científica, porque documenta procedimientos, experimenta, compara y abre preguntas metodológicas relevantes. Pública, porque se inscribe en una obligación mayor: fortalecer las capacidades del Estado para buscar, identificar y restituir. En un país con miles de personas desaparecidas y una crisis persistente de cuerpos sin identificar, toda mejora técnica debe medirse por su capacidad de acercar respuestas concretas a las familias.</p>
            <p>Este volumen no presenta la tecnología como una solución mágica. Tampoco romantiza la ciencia. La coloca en su justo lugar: como una herramienta poderosa, siempre que sea independiente, verificable, interdisciplinaria y consciente de sus límites. La ciencia puede ayudar a desmentir versiones oficiales inconsistentes; puede orientar búsquedas; puede preservar pruebas; puede identificar restos; puede devolver nombres. Pero para hacerlo debe estar acompañada de voluntad institucional, trazabilidad, transparencia y compromiso con los derechos humanos.</p>
            <p>Buscar a personas desaparecidas es enfrentar una forma extrema de violencia y también una forma extrema de incertidumbre. Identificar y restituir a una persona no repara todo el daño, pero rompe una parte del silencio. Permite que una familia sepa. Permite que una historia vuelva a ser nombrada. Permite que una sociedad mire de frente aquello que se quiso ocultar.</p>
            <p>Por eso celebro la aparición de este segundo volumen. Porque no se conforma con describir la urgencia de buscar: propone caminos concretos para hacerlo mejor. Construye conocimiento donde antes podía haber intuición. Ordena preguntas donde antes había dispersión. Integra disciplinas donde antes había esfuerzos aislados. Y recuerda algo fundamental: toda innovación científica en materia de búsqueda solo tiene sentido si se orienta a una finalidad humana.</p>
            <p>La naturaleza puede guardar rastros. La ciencia puede ayudar a interpretarlos. Pero la responsabilidad de buscar, identificar y restituir sigue siendo una obligación ética y política. Este libro aporta precisamente a esa tarea: convertir el conocimiento en una herramienta de dignidad.</p>
          </div>
        </details>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/prologo-luis-fondebrider.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/prologo-luis-fondebrider.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
        </div>
      </article>

      <div class="hl-pair">
        <article class="hl-card">
          <a class="hl-cover " href="#volume-2" aria-label="Volume 2"><img src="/images/libro-vol2-cover-web.jpg" alt="Cover of volume 2: Aptitud territorial para inhumación, paisajes de antes de la fosa" width="1000" height="1000" loading="lazy"></a>
          <div class="hl-body">
            <div class="hl-kicker"><span data-en="Introduction" data-es="Introducción">Introduction</span> · <a href="#volume-2" data-en="Volume 2" data-es="Volumen 2">Volume 2</a></div>
            <blockquote class="hl-quote"><p data-en="“Even in the most adverse settings, nature keeps traces. And as long as there are traces, there remains the possibility of reconstructing what happened and finding answers that ease the pain of uncertainty.”" data-es="«Incluso en los escenarios más adversos, la naturaleza conserva huellas. Y mientras existan huellas, prevalece también la posibilidad de reconstruir trayectorias y encontrar respuestas que mitiguen el dolor de la incertidumbre.»">“Even in the most adverse settings, nature keeps traces. And as long as there are traces, there remains the possibility of reconstructing what happened and finding answers that ease the pain of uncertainty.”</p></blockquote>
            <details class="hl-signers">
              <summary><span data-en="Signed by nine heads of institutions in Mexico, Colombia and the UK" data-es="Firmada por nueve titulares de instituciones de México, Colombia y Reino Unido">Signed by nine heads of institutions in Mexico, Colombia and the UK</span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></summary>
              <ul>
              <li><strong>Leonardo Lomelí Vanegas</strong> <span data-en="Rector, National Autonomous University of Mexico (UNAM)" data-es="Rector de la Universidad Nacional Autónoma de México">Rector, National Autonomous University of Mexico (UNAM)</span></li>
              <li><strong>Karla Alejandrina Planter Pérez</strong> <span data-en="Rector General, University of Guadalajara" data-es="Rectora general de la Universidad de Guadalajara">Rector General, University of Guadalajara</span></li>
              <li><strong>Susannah Goshko</strong> <span data-en="British Ambassador to Mexico" data-es="Embajadora del Reino Unido en México">British Ambassador to Mexico</span></li>
              <li><strong>Luz Janeth Forero Martínez</strong> <span data-en="Director General, Search Unit for Persons Deemed Disappeared (UBPD), Colombia" data-es="Directora general de la Unidad de Búsqueda de Personas dadas por Desaparecidas de Colombia">Director General, Search Unit for Persons Deemed Disappeared (UBPD), Colombia</span></li>
              <li><strong>Martha Lidia Pérez Gumecindo</strong> <span data-en="National Search Commissioner, Mexico" data-es="Comisionada nacional de búsqueda en México">National Search Commissioner, Mexico</span></li>
              <li><strong>Víctor Hugo Ávila Barrientos</strong> <span data-en="Search Commissioner, Jalisco" data-es="Comisionado de búsqueda en Jalisco">Search Commissioner, Jalisco</span></li>
              <li><strong>Pablo López Ramírez</strong> <span data-en="Director General, CentroGeo" data-es="Director general del Centro de Investigación en Ciencias de Información Geoespacial">Director General, CentroGeo</span></li>
              <li><strong>Ciaran Martin</strong> <span data-en="Blavatnik School of Government, University of Oxford; founding head of the UK National Cyber Security Centre" data-es="Escuela de Gobierno Blavatnik de la Universidad de Oxford, y exdirector fundador del National Cyber Security Centre del Reino Unido">Blavatnik School of Government, University of Oxford; founding head of the UK National Cyber Security Centre</span></li>
              <li><strong>Arturo Reyes Sandoval</strong> <span data-en="Director General, National Polytechnic Institute (IPN)" data-es="Director general del Instituto Politécnico Nacional">Director General, National Polytechnic Institute (IPN)</span></li>
              </ul>
            </details>
        <details class="hl-read">
          <summary class="hl-read-sum"><span data-en="Read the full introduction" data-es="Leer la introducción completa">Read the full introduction</span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></summary>
          <div class="hl-text" data-lang-block="en" lang="en">
            <p>The disappearance of people is not only about absence: it also means the fracturing of entire communities, the daily suspension of hope and a profound transformation in the relationship families have with the land. In Mexico, and particularly in Jalisco, the search for victims has forced us to rethink the traditional limits of science, of institutions and of human sensitivity itself in the face of the landscape.</p>
            <p>Even in the most adverse settings, nature keeps traces. And as long as there are traces, there remains the possibility of reconstructing what happened and finding answers that ease the pain of uncertainty.</p>
            <p>This is the context for the second volume of Interpretar la naturaleza para encontrar a quienes nos faltan, a collective work that deepens the thesis set out in the first publication: that the environment can be read as a living system of clues. Earth, plants, temperature, insects, geomorphological changes, moisture, the chemical composition of the soil and the invisible transformations of the landscape all leave traces. Nature records. It keeps memory. And, when it is interpreted through rigorous methodologies, it can help locate clandestine burial sites and strengthen institutional search capacities.</p>
            <p>This volume is not merely an editorial sequel. Above all, it consolidates an unprecedented interdisciplinary effort that brings together universities, public institutions, forensic specialists and people committed to families’ right to find those they are looking for. Rather than isolated approaches, it proposes an integrated vision in which different disciplines talk to one another to build a common language across institutions and searching families: interpreting the changes in the environment caused by the clandestine concealment of bodies.</p>
            <p>The consolidation of this research, now reflected in this volume, has been made possible by the progressive strengthening of institutional alliances and of funding mechanisms for scientific innovation applied to the search for persons. Notable in this process is the stronger participation of the British government, through its embassy, whose support has widened the technical reach of the project and consolidated several lines of research developed across the forensic experimental sites. Likewise, the Secretariat of Science, Humanities, Technology and Innovation (SECIHTI), which through the Centre for Research in Geospatial Information Sciences (CentroGeo) has led, guided, accompanied, coordinated and strengthened every stage of this project since its inception, has maintained and renewed its institutional participation by allocating funds to strengthen the scientific and technological capacities of the research, recognising its humanitarian, social and scientific reach. The National Search Commission, for its part, has maintained a significant financial collaboration for the technological equipment used to produce results.</p>
            <p>An important part of this process has also been the coordination of academic and government institutions that made it possible to set up and sustain several experimental sites. Through these multilateral efforts, research space at the University of Guadalajara was expanded at the University Centre for Biological and Agricultural Sciences and the University Centre of Tlajomulco, while the site at the University Centre of Tonalá was maintained. The experimental site at the Polytechnic University of the Guadalajara Metropolitan Area has also been maintained and monitored; finally, an additional experimental site was set up in Huentitán, on forested land provided by the municipal government of Guadalajara.</p>
            <p>Added to this is the outstanding and constant interdisciplinary participation of professionals and researchers from many fields, based at institutions such as the Costa Sur and Sur University Centres, both of the University of Guadalajara — present since the project’s earliest reflections through its Museum of Environmental Sciences —; the Polytechnic University of the Guadalajara Metropolitan Area, which has innovated and opened new scientific lines for the search for persons; and the National Autonomous University of Mexico, through its Institute of Geophysics and Faculty of Engineering, which has diversified the geophysical approaches and added new tests to understand the electromagnetic and seismic readings and patterns of clandestine burials. The University of Oxford, for its part, contributed fundamentally to the project’s international reach and connections.</p>
            <p>In the same vein, it is worth underlining the determination of the Government of the State of Jalisco, through the Jalisco State Search Commission, to provide the budget, logistics, infrastructure and scientific staff that have made it possible to carry out and coordinate this applied research initiative. Taken together, these processes reflect a growing understanding that the search for disappeared persons demands not only operational capacity in the field, but also sustained investment in scientific knowledge, technology, territorial analysis and interdisciplinary cooperation.</p>
            <p>The experience built in Jalisco has also begun to reach beyond the state’s borders. The research and methodologies developed around multidisciplinary monitoring of the environment have been shared with search authorities in Guanajuato, Zacatecas and San Luis Potosí, and with families of disappeared persons in Nayarit. This exchange of knowledge and experience has allowed the model to keep growing: San Luis Potosí already has an experimental site inspired by this effort, and a new site is planned in Zacatecas. What began as a local initiative is gradually becoming a network of scientific and humanitarian collaboration that seeks to strengthen search capacities in different parts of the country.</p>
            <p>The project’s international dimension has also been consolidated through the exchange of knowledge with mechanisms and bodies specialising in disappeared persons outside Mexico. In addition to the collaboration developed with Colombia, what was learned from this research made it possible to establish working links with the United Nations Independent Institution on Missing Persons in the Syrian Arab Republic (IIMP), and with Syria’s National Commission for Missing Persons. In that context, methodological information and analysis on territorial suitability for locating clandestine graves were shared, offering useful tools in the face of the dynamics of mass disappearance that persist there. This international dialogue shows that, although historical, political and cultural contexts differ, the need to develop scientific methodologies to search for disappeared persons is today a global challenge.</p>
            <p>The texts gathered here show how scientific knowledge can leave strictly academic spaces to become a concrete tool for humanitarian search. The work documents experiences at several experimental plots in Jalisco, where the physical, chemical, biological and spatial processes associated with the decomposition and reintegration of organic matter in the soil have been systematically monitored. Far from being merely technical, the articles also reflect a deep ethical awareness: every data point analysed, every thermal anomaly, every spectral variation or change in the terrain ultimately points to the absence of a person.</p>
            <p>The evolution of these experimental sites also reflects the project’s methodological and operational growth. While the first volume documented two experimental sites, this second phase brings in results from four different plots and a fifth experimental site with particularly relevant characteristics. Unlike the controlled burial sites developed earlier, this new site is in the Barranca de Huentitán, a setting where criminal dynamics involve not clandestine burial but the dumping of bodies. As a result, the scientific questions change too. The project uses segmented GPS devices and camera traps to monitor how scavenging fauna interact with remains and to analyse the distances and dispersal patterns associated with the movement of anatomical segments. In doing so, the research widens its view to ecological and taphonomic processes that have historically been little explored in Mexican forensic contexts.</p>
            <p>This methodological growth has also made it possible to explore technologies new to the national forensic context. This volume documents, for the first time in Mexico, the use of hyperspectral technology to detect patterns and substances associated with the concealment of bodies (corrosive substances, diesel, blood, cartridge cases, among others) in order to detect spectral signatures. This opens a new line of research in forensic remote sensing, exploring whether the spectral responses of vegetation and soil can reveal indirect evidence of criminal activity that might go unnoticed to the naked eye.</p>
            <p>The scientific research carried out in this inter-institutional effort is not limited to generating new knowledge; it is done to build concrete results that have already materialised: the methods described here have led to the location and identification of people. This book bears witness to that, in detail.</p>
            <p>Among these experiences, the work also includes an international collaboration with Colombia, in which the multidisciplinary analysis of a soil sample from a long-standing burial site made it possible to corroborate the presence of buried victims. Chemical analysis in particular, by identifying compounds associated with human decomposition, showed that even after long periods of time the soil keeps persistent traces of what happened in it. This exercise not only demonstrates the scientific value of the methodologies developed, but reaffirms an idea that runs through the whole work: the earth keeps memory, even when time seems to have erased all visible evidence.</p>
            <p>Likewise, one of the contributions to this volume sets out several successful cases resulting from the combined application of multidisciplinary methodologies in the Guadalajara metropolitan area. Through analysis of normalised vegetation indices, Espacio Clandestino studies, electrical resistivity tests and monitoring with thermal cameras, it documents processes that led to the location of clandestine burial sites, bringing a measure of peace to the families of the people recovered there. Perhaps one of the most significant contributions lies in how the knowledge accumulated in taphonomy has also helped to strengthen hypotheses of human identity. Understanding the accelerated decomposition caused by certain environmental conditions made it possible to revisit preliminary interpretations of recovered skeletal remains, avoiding the mistaken assumption of long post-mortem intervals and adjusting proposed matches with disappeared persons. In this way, scientific knowledge not only guides where to search, but also helps to understand more precisely who might be being found, strengthening a method of contextual analysis for human identification that in Jalisco has already become an official inter-institutional protocol.</p>
            <p>The impact of this learning has also begun to transform institutional field-search practices. Building on the knowledge generated at the experimental sites described in this work, it has become established good practice for General Searches based on context analysis to include assessments of territorial suitability for clandestine burial and other forms of body concealment. This has made search operations more efficient, prioritising areas whose conditions match one of the three landscapes analysed in this volume. As a result, searches no longer depend only on the information provided or requested by indirect victims of disappearance, but also on what the scientific analysis of the territory allows us to infer. In this way, the project’s knowledge is beginning to translate into concrete public-policy tools and into new, preventive, analytical and humanitarian ways of approaching the territory.</p>
            <p>This book starts from the conviction that science must not remain indifferent to human pain, and that knowledge can become a concrete tool for giving back names, stories and certainty to those who have been reduced to silence.</p>
            <p>In a country where disappearance has profoundly transformed people’s relationship with the land, interpreting nature also means learning to listen to what the landscape is trying to tell us. To warn us. To cry out to us.</p>
            <p>Perhaps that is, at heart, one of the deepest lessons of this work: to understand that, even amid devastation, nature keeps speaking. The altered landscape, the disturbed soil, the different vegetation, the thermal anomalies, or even the persistent silence of certain places, are beginning to reveal themselves as fragments of a language we are only starting to understand. This volume is not a final conclusion, but the first advances along a much broader scientific, technical and human path; the opening lines of a great book that has yet to be deciphered, until we can interpret nature to find those we are missing with greater precision, sensitivity and certainty.</p>
            <p>Every experimental site, every field search, every territorial analysis and every finding are small steps in research that continues to be built collectively. Yet it is precisely these advances — however small they may seem against the scale of the crisis — that sustain the conviction to keep going. Because every clue understood, every pattern identified and every answer the earth offers inspires us to keep searching, researching and refining the tools that can give back a name, a story and a place in the world to those who are still waiting to come home.</p>
            <p class="hl-note">English translation by FOUND. The published original is in Spanish: switch to ES above, or download the PDF.</p>
          </div>
          <div class="hl-text" data-lang-block="es" lang="es" hidden>
            <p>La desaparición de personas no se trata únicamente de la ausencia: implica también la fractura de comunidades enteras, la suspensión cotidiana de la esperanza y la transformación profunda de la relación que las familias mantienen con el territorio. En México, y particularmente en Jalisco, la búsqueda de víctimas nos ha obligado a replantear los límites tradicionales de la ciencia, de las instituciones y de la propia sensibilidad humana frente al paisaje.</p>
            <p>Incluso en los escenarios más adversos, la naturaleza conserva huellas. Y mientras existan huellas, prevalece también la posibilidad de reconstruir trayectorias y encontrar respuestas que mitiguen el dolor de la incertidumbre.</p>
            <p>En este contexto surge el segundo volumen de Interpretar la naturaleza para encontrar a quienes nos faltan, una obra colectiva que profundiza la tesis iniciada en la primera publicación: la posibilidad de leer el entorno como un sistema vivo de indicios. La tierra, las plantas, la temperatura, los insectos, las alteraciones geomorfológicas, la humedad, la composición química del suelo y las transformaciones invisibles del paisaje dejan rastros. La naturaleza registra. Conserva memoria. Y, cuando se le interpreta mediante metodologías rigurosas, puede contribuir a la localización de espacios de inhumación clandestina y al fortalecimiento de las capacidades institucionales de búsqueda.</p>
            <p>Este volumen no representa únicamente una continuidad editorial. Constituye, sobre todo, la consolidación de un esfuerzo interdisciplinario sin precedentes en el que convergen universidades, instituciones públicas, especialistas forenses y personas comprometidas con el derecho de las familias a encontrar a quienes buscan. A diferencia de aproximaciones aisladas, aquí se propone una visión integral en la que distintas disciplinas dialogan entre sí para construir un lenguaje común desde las diferentes instituciones y las familias buscadoras: interpretar las alteraciones del entorno derivadas de la ocultación clandestina de cuerpos.</p>
            <p>La consolidación de esta investigación, ahora reflejada en el presente volumen, ha sido posible a partir del fortalecimiento progresivo de alianzas institucionales y mecanismos de financiamiento orientados a la innovación científica aplicada a la búsqueda de personas. En este proceso destaca la participación robustecida del gobierno británico, a través de su embajada, cuyo acompañamiento ha permitido ampliar los alcances técnicos del proyecto y consolidar distintas líneas de investigación desarrolladas a lo largo de los espacios de experimentación forense. Del mismo modo, la Secretaría de Ciencia, Humanidades, Tecnología e Innovación (SECIHTI), que a través del Centro de Investigación en Ciencias de Información Geoespacial (CentroGeo) ha encabezado, orientado, acompañado, coordinado y fortalecido cada una de las etapas de este proyecto desde su génesis, también ha mantenido y renovado su participación institucional mediante la asignación de recursos económicos destinados al fortalecimiento de las capacidades científicas y tecnológicas de la investigación, reconociendo el alcance humanitario, social y científico que ésta representa. La Comisión Nacional de Búsqueda, por su parte, ha mantenido una destacada colaboración financiera para la consolidación material de equipos tecnológicos utilizados para la generación de resultados.</p>
            <p>Parte importante de este proceso, ha implicado también la articulación de instituciones académicas y gubernamentales que han permitido la instalación y permanencia de distintos espacios de experimentación. En ese contexto, mediante la suma de esfuerzos multilaterales, en las instalaciones de la Universidad de Guadalajara, se aumentaron los espacios de investigación en el Centro Universitario de Ciencias Biológicas y Agropecuarias y del Centro Universitario de Tlajomulco, manteniéndose además el espacio del Centro Universitario de Tonalá. Por su parte, se ha mantenido y monitoreado el espacio de experimentación instalado en la Universidad Politécnica de la Zona Metropolitana de Guadalajara; finalmente, se instaló también un espacio adicional de experimentación de Huentitán, en un terreno forestal facilitado por el gobierno municipal de Guadalajara.</p>
            <p>A lo anterior se suma la destacada y constante participación interdisciplinaria de profesionales, investigadoras e investigadores provenientes de diversas áreas del conocimiento, adscritos a instituciones como los Centros Universitarios de la Costa Sur y del Sur, ambos de la Universidad de Guadalajara—la cual ha estado presente desde las reflexiones iniciales de este proyecto a través del Museo de Ciencias Ambientales—; la Universidad Politécnica de la Zona Metropolitana de Guadalajara, que ha innovado y revolucionado nuevas líneas científicas para la búsqueda de personas; la Universidad Nacional Autónoma de México, a través del Instituto de Geofísica y la Facultad de Ingeniería que ha diversificado las formas geofísicas e incorporado nuevas pruebas para lograr entender las lecturas y patrones electromagnéticos y sísmicos de las inhumaciones clandestinas. Por su parte, la Universidad de Oxford abonó de manera fundamental a la proyección internacional y enlaces del proyecto.</p>
            <p>En el mismo sentido, resulta relevante subrayar la determinación del Gobierno del Estado de Jalisco, a través de la Comisión de Búsqueda de Personas del Estado de Jalisco, para dotar de recursos presupuestales, logísticos, infraestructura y personal científico que han permitido materializar y coordinar esta iniciativa de investigación aplicada. En conjunto, estos procesos reflejan una comprensión cada vez más amplia de que la búsqueda de personas desaparecidas exige no sólo capacidades operativas en campo, sino también inversión sostenida en conocimiento científico, tecnología, análisis territorial y cooperación interdisciplinaria.</p>
            <p>La experiencia desarrollada en Jalisco ha comenzado, además, a trascender las fronteras del propio estado. La investigación y las metodologías construidas en torno al monitoreo multidisciplinario del entorno han sido compartidas con autoridades involucradas en la búsqueda de personas en Guanajuato, Zacatecas y San Luis Potosí, así como con familias de personas desaparecidas en Nayarit. Este intercambio de conocimientos y experiencias ha permitido que el modelo continúe expandiéndose: en San Luis Potosí ya existe un espacio de experimentación inspirado en este esfuerzo, mientras que en Zacatecas se proyecta la apertura de un nuevo sitio. Así, lo que comenzó como una iniciativa local se transforma gradualmente en una red de colaboración científica y humanitaria que busca fortalecer las capacidades de búsqueda en distintos territorios del país.</p>
            <p>La dimensión internacional del proyecto también se ha consolidado a partir del intercambio de conocimientos con mecanismos y organismos especializados en desaparición de personas fuera de México. Además de la colaboración desarrollada con Colombia, el aprendizaje derivado de esta investigación permitió establecer vínculos de trabajo con la Institución Independiente sobre Personas Desaparecidas en la República Árabe Siria (IIMP) de la Organización de las Naciones Unidas, así como con la Comisión Nacional para las Personas Desaparecidas de Siria. En ese contexto, se compartió información metodológica y análisis relacionados con aptitud territorial para la localización de fosas clandestinas, aportando herramientas útiles frente a las dinámicas de desaparición masiva que persisten en dicho territorio. Este diálogo internacional evidencia que, aunque los contextos históricos, políticos y culturales sean distintos, la necesidad de desarrollar metodologías científicas para buscar a las personas desaparecidas constituye hoy un desafío global.</p>
            <p>Los textos reunidos muestran cómo el conocimiento científico puede abandonar los espacios estrictamente académicos para convertirse en una herramienta concreta de búsqueda humanitaria. La obra documenta experiencias desarrolladas en distintos polígonos experimentales de Jalisco, donde se han monitoreado de manera sistemática procesos físicos, químicos, biológicos y espaciales asociados a la descomposición y reintegración de la materia orgánica en el suelo. Lejos de reducirse a una mirada técnica, los artículos reflejan también una profunda conciencia ética: cada dato analizado, cada anomalía térmica, cada variación espectral o modificación del terreno remite, en última instancia, a la ausencia de una persona.</p>
            <p>La evolución de estos espacios de experimentación refleja también el crecimiento metodológico y operativo del proyecto. Mientras que en el primer volumen se documentaban dos sitios de experimentación, esta segunda fase incorpora resultados provenientes de cuatro polígonos distintos y un quinto espacio experimental con características particularmente relevantes. A diferencia de los sitios de inhumación controlada previamente desarrollados, este nuevo espacio se ubicó en la Barranca de Huentitán, un entorno donde las dinámicas criminales no se relacionan con la sepultura clandestina, sino con el arrojamiento de cuerpos. En consecuencia, las preguntas científicas también se transforman. El proyecto contempla el uso de dispositivos GPS segmentados y cámaras trampa para monitorear la interacción de la fauna carroñera con los restos y analizar las distancias y patrones de dispersión asociados al traslado de segmentos anatómicos. Con ello, la investigación amplía su mirada hacia procesos ecológicos y tafonómicos que históricamente han sido poco explorados en contextos forenses mexicanos.</p>
            <p>Este crecimiento metodológico también ha permitido explorar tecnologías inéditas en el contexto forense nacional. En este volumen se documenta, por primera vez en México, el uso de tecnología hiperespectral orientada a la detección de patrones y sustancias asociadas al ocultamiento de cuerpos (sustancias corrosivas, diésel, sangre, casquillos, entre otros) con el propósito de detectar firmas espectrales. Este ejercicio abre una nueva línea de investigación en materia de percepción remota forense, al explorar la posibilidad de identificar, mediante respuestas espectrales de la vegetación y del suelo, evidencias indirectas de actividades criminales que podrían pasar inadvertidas a simple vista.</p>
            <p>La investigación científica implementada en este esfuerzo interinstitucional no tiene un objetivo limitado a generar nuevos conocimientos, se hace para construir resultados concretos que ya se han materializado: los métodos aquí descritos han permitido la localización e identificación de personas. Este libro da testimonio y detalle de ello.</p>
            <p>Dentro de estas experiencias, la obra incorpora también una colaboración internacional con Colombia, en la que el análisis multidisciplinario de una muestra de suelo proveniente de un sitio de inhumación de larga data permitió corroborar la existencia de víctimas sepultadas. Particularmente desde el análisis químico, la identificación de compuestos asociados a procesos de descomposición humana evidenció que incluso después de largos periodos de tiempo el suelo conserva rastros persistentes de aquello que ocurrió en él. Este ejercicio no solo demuestra la utilidad científica de las metodologías desarrolladas, sino que reafirma una idea fundamental que atraviesa toda la obra: la tierra guarda memoria, aun cuando el tiempo pareciera haber borrado toda evidencia visible.</p>
            <p>De igual manera, uno de los trabajos integrados en este volumen expone diversos casos de éxito derivados de la aplicación articulada de metodologías multidisciplinarias en el área metropolitana de Guadalajara (AMG). A través del análisis de índices normalizados de vegetación, estudios de espacio clandestino, pruebas de resistividad eléctrica y monitoreo con cámaras térmicas, se documentan procesos que permitieron la localización de sitios de inhumación clandestina, dando con ello un poco de paz a las familias de las personas que fueron recuperadas en esos espacios. También, quizá uno de los aportes más relevantes radica en la manera en que el aprendizaje acumulado en materia tafonómica ha contribuido también a robustecer hipótesis de identidad humana. La comprensión de los efectos acelerados de descomposición derivados de ciertas condiciones ambientales permitió replantear interpretaciones preliminares sobre restos óseos recuperados, evitando asumir erróneamente largas temporalidades post mortem y ajustando las propuestas de correspondencia con personas desaparecidas. Así, el conocimiento científico no solo orienta hacia dónde buscar, sino también ayuda a comprender con mayor precisión a quién podría estarse encontrando, fortaleciéndose un método de análisis contextual para la identificación humana que, en Jalisco, ya se convirtió en un protocolo oficial de acción interinstitucional.</p>
            <p>El impacto de este aprendizaje ha comenzado también a transformar las prácticas institucionales de búsqueda en campo. A partir de los conocimientos generados en los espacios de experimentación descritos en esta obra, se ha consolidado como buena práctica que las Búsquedas Generalizadas sustentadas en análisis contextual incorporen evaluaciones de aptitud territorial para inhumaciones clandestinas y otras modalidades de ocultamiento de cuerpos. Esto ha permitido fortalecer la eficiencia operativa de las acciones de búsqueda, priorizando zonas que presentan condiciones compatibles con alguno de los tres paisajes analizados en este volumen. En consecuencia, las búsquedas ya no dependen exclusivamente de la información proporcionada o solicitada por víctimas indirectas de desaparición, sino también de aquello que el análisis científico del territorio permite inferir. De esta manera, el conocimiento derivado del proyecto comienza a traducirse en herramientas concretas de política pública y en nuevas formas de aproximarse al territorio desde una lógica preventiva, analítica y humanitaria.</p>
            <p>Este libro parte de la convicción de que la ciencia no debe permanecer indiferente frente al dolor humano y de que el conocimiento puede convertirse en una herramienta concreta para devolver nombres, historias y certezas a quienes han sido reducidos al silencio.</p>
            <p>En un país donde la desaparición ha transformado profundamente la relación de las personas con el territorio, interpretar la naturaleza implica también aprender a escuchar aquello que el paisaje intenta decirnos. Advertirnos. Gritarnos.</p>
            <p>Quizá esa sea, en el fondo, una de las lecciones más profundas de esta obra: comprender que, incluso en medio de la devastación, la naturaleza continúa hablando. El paisaje alterado, el suelo removido, la vegetación distinta, las anomalías térmicas o incluso el silencio persistente de ciertos lugares comienzan a revelarse como fragmentos de un lenguaje que apenas empezamos a entender. Este volumen no representa una conclusión definitiva, sino los primeros avances de un camino científico, técnico y humano mucho más amplio; las primeras líneas de un gran libro que todavía debe ser descifrado hasta alcanzar la capacidad de interpretar la naturaleza para encontrar a quienes nos faltan con mayor precisión, sensibilidad y certeza.</p>
            <p>Cada espacio de experimentación, cada búsqueda en campo, cada análisis territorial y cada hallazgo constituyen pequeños pasos dentro de una investigación que continúa construyéndose colectivamente. Sin embargo, son precisamente esos avances —por mínimos que parezcan frente a la magnitud de la crisis— los que sostienen la convicción de seguir adelante. Porque cada indicio comprendido, cada patrón identificado y cada respuesta que la tierra ofrece inspira a continuar buscando, investigando y perfeccionando las herramientas que permitan devolver un nombre, una historia y un lugar en el mundo a quienes aún siguen esperando regresar a casa.</p>
          </div>
        </details>
            <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/introduccion.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/introduccion.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          </div>
        </article>

        <article class="hl-card">
          <a class="hl-cover " href="#volume-3" aria-label="Volume 3"><img src="/images/libro-vol3-cover-web.jpg" alt="Cover of volume 3: Efectos de la inhumación en el paisaje" width="1000" height="1000" loading="lazy"></a>
          <div class="hl-body">
            <div class="hl-kicker"><span data-en="Prologue" data-es="Prólogo">Prologue</span> · <a href="#volume-3" data-en="Volume 3" data-es="Volumen 3">Volume 3</a></div>
            <blockquote class="hl-quote"><p data-en="“The territory changes, but the transformations it undergoes do not always erase what happened there.”" data-es="«El territorio cambia, pero las transformaciones que sufre no siempre borran lo que ocurrió en él.»">“The territory changes, but the transformations it undergoes do not always erase what happened there.”</p></blockquote>
            <p class="hl-by"><span class="hl-name">Graciela Gudiño Cabrera</span><span class="hl-role" data-en="Rector, University Centre for Biological and Agricultural Sciences (CUCBA), University of Guadalajara" data-es="Rectora del Centro Universitario de Ciencias Biológicas y Agropecuarias (CUCBA), Universidad de Guadalajara">Rector, University Centre for Biological and Agricultural Sciences (CUCBA), University of Guadalajara</span></p>
            <p class="hl-sub" data-en="The memory of nature: understanding how the land is transformed, to find those we are missing" data-es="La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan">The memory of nature: understanding how the land is transformed, to find those we are missing</p>
        <details class="hl-read">
          <summary class="hl-read-sum"><span data-en="Read the full prologue" data-es="Leer el prólogo completo">Read the full prologue</span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></summary>
          <div class="hl-text" data-lang-block="en" lang="en">
            <p>Among the essential functions of universities is to generate knowledge that can help us understand and address the great challenges facing our society. From the biological sciences, this task rests on the conviction that life is a complex system of permanent interactions between organisms and their environment, and that those interactions leave traces that can be observed, studied and interpreted through science.</p>
            <p>The University Centre for Biological and Agricultural Sciences (CUCBA) of the University of Guadalajara has historically built its academic vocation around the study of living systems, biodiversity, ecological processes and the relationships between organisms and their surroundings. From this perspective, taking part in the project Interpretar la naturaleza para encontrar a quienes nos faltan is both an opportunity and a responsibility: to put biological knowledge at the service of the search for disappeared persons, one of the most urgent human needs of our time.</p>
            <p>The disappearance of a person creates an absence that goes beyond the individual. It interrupts family histories, transforms communities and prolongs an uncertainty that demands answers built with sensitivity, rigour, responsibility and respect for human dignity. In the face of this reality, science plays an indispensable role by providing knowledge, methods and tools that help us understand what happens, reduce uncertainty and strengthen the processes aimed at search, identification, truth and restitution.</p>
            <p>The first volumes of this work have traced a progressive path towards understanding how science can contribute to forensic searches. The first volume opened the methodological and experimental exploration of new tools for interpreting the territory. The second asked what characteristics a territory has before it is altered, and how its natural and environmental conditions can be understood to guide a search. To that end, it analysed the landscape, soils, vegetation, geomorphology and other components that establish a baseline of conditions before any possible human intervention.</p>
            <p>This third volume represents a distinct and complementary stage. Its central question goes beyond what existed before the alteration: it now also explores what changes and what remains after it. When a territory is modified by a clandestine burial, it is not only what can be seen with the naked eye that changes. Physical, chemical and biological processes are also altered, and their manifestations can persist and evolve over time.</p>
            <p>A clandestine grave changes the structure of the soil, alters its physical and chemical properties, changes moisture and compaction, affects the availability of nutrients and can trigger responses in vegetation and in the associated biological communities. The territory is no longer just the setting where something happened; it becomes a dynamic system that records and preserves signals of that transformation.</p>
            <p>From the biological sciences we know that organisms and their environment are deeply interrelated. A change in soil conditions can produce responses in plants; the presence of decomposing organic matter sets off physical, chemical and biological processes; microorganisms, plants, fungi and arthropods take part in natural cycles that transform matter and leave traces of those processes. Understanding these interactions broadens the forensic view and shows that nature can provide relevant information when its signals are identified and interpreted through rigorous scientific methods.</p>
            <p>The chapters that make up this volume show precisely the richness of this multidisciplinary approach.</p>
            <p>Geophysics makes it possible to explore what remains hidden beneath the surface by identifying variations in the physical properties of the subsoil. Tools such as ground-penetrating radar, electrical resistivity, conductivity and seismic-wave analysis can detect anomalies that help pinpoint possible disturbances in the ground.</p>
            <p>Remote sensing and spatial analysis, for their part, make it possible to observe the territory from other scales and perspectives. LiDAR and multispectral, hyperspectral and thermal imagery can reveal subtle changes to the Earth’s surface that might go unnoticed by direct observation. These tools help to study changes in landscape structure, surface temperature, plant cover and the spectral response of vegetation.</p>
            <p>Soil science adds another fundamental dimension: understanding how physical and chemical changes can persist over time. Moisture, compaction, pH, nutrient availability and other soil properties can become complementary indicators when interpreted within a specific experimental and territorial context. Seen this way, the soil is recognised as a living, dynamic system, able to record transformations and preserve part of the history of what happened in it.</p>
            <p>Forensic botany and entomology, meanwhile, bring a perspective that is especially relevant from the biological sciences. Plants respond to the environmental conditions in which they grow, while arthropods take part in ecological processes related to decomposition. Studying these responses helps us understand how the natural processes that follow a burial can change local ecosystems, and how those changes can provide useful information to guide a search.</p>
            <p>Finally, experimental taphonomy brings in an understanding of the transformations that occur after death, and recognises that a body incorporated into an environment establishes new interactions with it. The relationship between biological remains, soil, microorganisms, fauna, vegetation and environmental conditions forms a complex, dynamic process whose study requires many disciplines to come together.</p>
            <p>One of the greatest strengths of these chapters lies in building knowledge through experimentation. In forensic search, no scientific tool should be assumed to be infallible. Methods require evaluation, comparison and validation, as well as a clear understanding of their scope and limitations. Science advances when it observes, asks questions, experiments, compares results, corrects itself and observes again. It is precisely this process that turns clues into evidence, and knowledge into tools that are useful to society.</p>
            <p>At the University of Guadalajara we recognise that the most complex problems of our time cannot be tackled from a single discipline or a single institution. The research presented here is the result of dialogue and collaboration between specialists in the biological and natural sciences, forensic science, geosciences, geospatial technologies and territorial analysis, brought together around a common purpose: to develop better scientific capacities to help find those we are missing.</p>
            <p>This effort also reaffirms the role of the public university as a place where knowledge takes on social meaning. Scientific research cannot remain detached from the needs of society. It must help to understand and address concrete problems, train new generations of specialists, generate reliable methodologies and strengthen the institutional capacities needed to face challenges of enormous complexity.</p>
            <p>In this context, interpreting nature means learning to recognise the signals that remain where apparently nothing is left, and understanding that ecosystems respond, transform and, in different ways, keep the memory of what happens in them.</p>
            <p>The territory changes, but the transformations it undergoes do not always erase what happened there. The chapters that follow show how those traces, read with the rigour that science demands, can become evidence, and that evidence, new possibilities of finding those we are missing.</p>
            <p class="hl-note">English translation by FOUND. The published original is in Spanish: switch to ES above, or download the PDF.</p>
          </div>
          <div class="hl-text" data-lang-block="es" lang="es" hidden>
            <p>Las universidades tienen entre sus funciones esenciales generar conocimiento capaz de contribuir a la comprensión y atención de los grandes desafíos de nuestra sociedad. Desde las ciencias biológicas, esta tarea parte de la convicción de que la vida constituye un sistema complejo de interacciones permanentes entre los organismos y su ambiente, y de que esas interacciones producen huellas que pueden ser observadas, estudiadas e interpretadas mediante la ciencia.</p>
            <p>El Centro Universitario de Ciencias Biológicas y Agropecuarias (CUCBA) de la Universidad de Guadalajara ha construido históricamente su vocación académica en torno al estudio de los sistemas vivos, la biodiversidad, los procesos ecológicos y las relaciones entre los organismos y su entorno. Desde esta perspectiva, participar en el proyecto Interpretar la naturaleza para encontrar a quienes nos faltan representa la oportunidad y, al mismo tiempo, la responsabilidad de poner el conocimiento biológico al servicio de la búsqueda de personas desaparecidas, una de las necesidades humanas más urgentes de nuestro tiempo.</p>
            <p>La desaparición de una persona genera una ausencia que trasciende lo individual. Interrumpe historias familiares, transforma comunidades y prolonga una incertidumbre que demanda respuestas construidas con sensibilidad, rigor, responsabilidad y respeto a la dignidad humana. Frente a esta realidad, la ciencia desempeña un papel indispensable al aportar conocimientos, métodos y herramientas que permiten comprender los fenómenos, reducir incertidumbres y fortalecer los procesos orientados a la búsqueda, la identificación, la verdad y la restitución.</p>
            <p>Los primeros volúmenes de esta obra han trazado un camino progresivo para comprender de qué manera la ciencia puede contribuir a las búsquedas forenses. El primer volumen abrió la exploración metodológica y experimental de nuevas herramientas para interpretar el territorio. El segundo indagó qué características tiene un territorio antes de ser alterado y cómo podemos comprender sus condiciones naturales y ambientales para orientar una búsqueda. Para eso, se analizaron el paisaje, los suelos, la vegetación, la geomorfología y otros componentes que permiten establecer una referencia de las condiciones previas a una posible intervención humana.</p>
            <p>Este tercer volumen representa una etapa distinta y complementaria. Su pregunta central va más allá de qué existía antes de la alteración, pues ahora también explora qué cambia y qué permanece después de ella. Cuando un territorio es modificado por una inhumación clandestina, no cambia únicamente aquello que puede observarse a simple vista. También se alteran procesos físicos, químicos y biológicos cuyas manifestaciones pueden persistir y evolucionar con el paso del tiempo.</p>
            <p>Una fosa clandestina modifica la estructura del suelo, altera sus propiedades físicas y químicas, cambia las condiciones de humedad y compactación, incide en la disponibilidad de nutrientes y puede generar respuestas en la vegetación y en las comunidades biológicas asociadas. El territorio deja de ser solo el escenario donde ocurrió un hecho para convertirse en un sistema dinámico que registra y conserva señales de esa transformación.</p>
            <p>Desde las ciencias biológicas sabemos que los organismos y su ambiente se encuentran profundamente interrelacionados. Una modificación en las condiciones del suelo puede producir respuestas en las plantas; la presencia de materia orgánica en descomposición desencadena procesos físicos, químicos y biológicos; microorganismos, plantas, hongos y artrópodos participan en ciclos naturales que transforman la materia y dejan rastros de esos procesos. Comprender estas interacciones permite ampliar la mirada forense y reconocer que la naturaleza puede aportar información relevante cuando sus señales son identificadas e interpretadas mediante métodos científicos rigurosos.</p>
            <p>Los siguientes capítulos que integran este volumen muestran precisamente la riqueza de esta aproximación multidisciplinaria.</p>
            <p>La geofísica permite explorar aquello que permanece oculto bajo la superficie mediante la identificación de variaciones en las propiedades físicas del subsuelo. Herramientas como el georradar, la resistividad eléctrica, la conductividad y el análisis de ondas sísmicas permiten detectar anomalías que pueden orientar la identificación de posibles alteraciones del terreno.</p>
            <p>Por su parte, la percepción remota y el análisis espacial hacen posible observar el territorio desde otras escalas y perspectivas. Las tecnologías LiDAR y las imágenes multiespectrales, hiperespectrales y térmicas llevan a identificar modificaciones sutiles de la superficie terrestre que podrían pasar inadvertidas mediante la observación directa. Estas herramientas contribuyen a estudiar cambios en la estructura del paisaje, la temperatura superficial, la cobertura vegetal y la respuesta espectral de la vegetación.</p>
            <p>La ciencia del suelo aporta otra dimensión fundamental, la de comprender de qué manera las alteraciones físicas y químicas pueden persistir a través del tiempo. La humedad, la compactación, el pH, la disponibilidad de nutrientes y otras propiedades edáficas pueden convertirse en indicadores complementarios cuando se interpretan dentro de un contexto experimental y territorial específico. Bajo este prisma, se reconoce al suelo como un sistema vivo y dinámico, capaz de registrar transformaciones y conservar parte de la historia de lo ocurrido en él.</p>
            <p>Ahora bien, la botánica y la entomología forense incorporan una óptica especialmente relevante desde las ciencias biológicas. Las plantas responden a las condiciones ambientales en las que crecen, mientras que los artrópodos intervienen en procesos ecológicos relacionados con la descomposición. Estudiar estas respuestas permite comprender cómo los procesos naturales posteriores a una inhumación pueden modificar los ecosistemas locales y de qué manera esas modificaciones pueden aportar información útil para orientar una búsqueda.</p>
            <p>Finalmente, la tafonomía experimental integra la comprensión de los procesos de transformación que ocurren después de la muerte y reconoce que un cuerpo incorporado a un ambiente establece nuevas interacciones con él. La relación entre restos biológicos, suelo, microorganismos, fauna, vegetación y condiciones ambientales conforma un proceso complejo y dinámico cuyo estudio exige la convergencia de múltiples disciplinas.</p>
            <p>Uno de los mayores valores de los siguientes capítulos reside en la construcción de conocimiento a partir de la experimentación. En la búsqueda forense, ninguna herramienta científica debe asumirse como una respuesta infalible. Los métodos requieren evaluación, comparación y validación, así como una comprensión clara de sus alcances y limitaciones. La ciencia avanza cuando observa, formula preguntas, experimenta, contrasta resultados, corrige y vuelve a observar. Es justamente ese proceso el que permite transformar indicios en evidencia y conocimiento en herramientas útiles para la sociedad.</p>
            <p>Desde la Universidad de Guadalajara reconocemos que los problemas más complejos de nuestro tiempo no pueden abordarse desde una sola disciplina ni desde una sola institución. La investigación que se presenta aquí es resultado del diálogo y la colaboración entre especialistas en ciencias biológicas y naturales, ciencias forenses, geociencias, tecnologías geoespaciales y análisis territorial, articulados alrededor de un propósito común, desarrollar mejores capacidades científicas para contribuir a encontrar a quienes nos faltan.</p>
            <p>Este esfuerzo reafirma también el papel de la universidad pública como un espacio en el que el conocimiento adquiere sentido social. La investigación científica no puede permanecer ajena a las necesidades de la sociedad. Debe contribuir a comprender y atender problemas concretos, formar nuevas generaciones de especialistas, generar metodologías confiables y fortalecer las capacidades institucionales necesarias para enfrentar desafíos de enorme complejidad.</p>
            <p>En este contexto, interpretar la naturaleza significa aprender a reconocer las señales que permanecen ahí donde aparentemente nada queda, y comprender que los ecosistemas responden, se transforman y, de distintas maneras, conservan la memoria de aquello que ocurre en ellos.</p>
            <p>El territorio cambia, pero las transformaciones que sufre no siempre borran lo que ocurrió en él. Los capítulos que siguen muestran cómo esas huellas, leídas con el rigor que la ciencia exige, pueden convertirse en evidencia, y esta evidencia, en nuevas posibilidades de encontrar a quienes nos faltan.</p>
          </div>
        </details>
            <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/prologo-graciela-gudino-cabrera.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/prologo-graciela-gudino-cabrera.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          </div>
        </article>
      </div>
    </section>

    <!-- THE BOOKS — volumes 1, 2 and 3 -->
    <section class="pub-section bk-scope" id="books">
      <div class="pub-section-header">
        <h2 class="pub-title" id="title-book">The Books</h2>
      </div>

      <!-- VOLUME 1 -->
      <div class="bk-vol" id="volume-1" data-total="17">
      <div class="bk-pill">
        <article class="pub-card pub-card-featured bk-pill-book">
          <div class="pub-card-inner">
            <div class="pub-card-text">
              <div class="pub-card-topline">
                <span class="pub-emoji">📘</span>
                <span class="pub-pill" data-en="VOLUME 1" data-es="VOLUMEN 1">VOLUME 1</span>
              </div>

              <h3 class="pub-item-title" id="book-title">
                Interpreting Nature to Locate Those We Are Missing
              </h3>

              <p class="pub-meta" id="book-meta">
                CentroGeo &amp; SECIHTI · ISBN: 978-607-59992
              </p>

              <p class="pub-desc" id="book-desc">
                This volume brings together biological, physical, and earth sciences to design and test methods for detecting clandestine graves.
              </p>

              <p class="pub-desc" id="book-desc2">
                Volumes 2 and 3, published in December 2026, follow below.
              </p>
            </div>

            <div class="pub-card-media bk-cover-photo">
              <img src="/images/the-book-web.jpg" alt="FOUND book cover" loading="lazy" class="loading" onload="this.classList.remove('loading')">
            </div>
          </div>
        </article>

      <!-- chapters, collapsed until the bar or the cover is clicked -->
      <details class="bk-wrap">
        <summary class="bk-bar">
          <span class="bk-bar-main">
            <span class="bk-bar-title" data-en="Chapter downloads" data-es="Descarga de capítulos">Chapter downloads</span>
            <span class="bk-bar-meta">
              <span class="fxb">{</span><span class="bk-stats" data-en="17 chapters · free download" data-es="17 capítulos · descarga gratuita">17 chapters · free download</span><span class="fxb">}</span>
              <span class="bk-bar-cta" data-en="Click here" data-es="Haz clic aquí">Click here</span>
            </span>
            <svg class="bk-bar-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
          </span>
          <span class="bk-bar-hint" data-en="Every chapter can be opened in the browser or downloaded as a PDF." data-es="Cada capítulo puede abrirse en el navegador o descargarse en PDF.">Every chapter can be opened in the browser or downloaded as a PDF.</span>
        </summary>
        <div class="bk-wrap-body">

      <div class="bk-tools">
        <div class="bk-search-wrap">
          <svg class="bk-search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" class="bk-search" autocomplete="off" data-ph-en="Filter by title, author or topic…" data-ph-es="Filtrar por título, autoría o tema…">
        </div>
        <button type="button" class="bk-btn bk-toggle-all" data-en="Expand all" data-es="Abrir todo">Expand all</button>
        <span class="bk-count"></span>
      </div>

      <div class="bk-list">
      <div class="bk-part" data-part="p1"><span class="bk-part-name" data-en="Searching mothers and citizen science" data-es="Madres buscadoras y ciencia ciudadana">Searching mothers and citizen science</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="1" data-find="interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en jalisco interpreting signals in nature: buscadoras’ knowledge shaping search practices in jalisco miguel moctezuma barraza karina g. garcía reyes">
        <summary class="bk-ch-head">
          <span class="bk-num">01</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco" data-es="Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco">Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco</span><span class="bk-ch-who" data-en="Miguel Moctezuma Barraza and Karina G. García Reyes" data-es="Miguel Moctezuma Barraza y Karina G. García Reyes">Miguel Moctezuma Barraza and Karina G. García Reyes</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 63–106</span><span class="bk-ch-size" data-en="38 pp" data-es="38 págs.">38 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco" data-es="Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco">Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-01-interpretando-senales-naturaleza.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-01-interpretando-senales-naturaleza.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Moctezuma Barraza, M. and García Reyes, K. G. (2024) &#x27;Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco&#x27; [Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 63–106." data-es="Moctezuma Barraza, M. y García Reyes, K. G. (2024) &#x27;Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 63–106.">Moctezuma Barraza, M. and García Reyes, K. G. (2024) 'Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco' [Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 63–106.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="2" data-find="saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras knowledge born of pain: testimonies and proposals of the searching mothers josé darío pereira benítez eduardo santana castellón tunuari roberto chávez gonzález lourdes andrea linton padilla gabriel aquiles gonzález ruiz">
        <summary class="bk-ch-head">
          <span class="bk-num">02</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Knowledge born of pain: testimonies and proposals of the searching mothers" data-es="Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras">Knowledge born of pain: testimonies and proposals of the searching mothers</span><span class="bk-ch-who" data-en="José Darío Pereira Benítez, Eduardo Santana Castellón, Tunuari Roberto Chávez González, Lourdes Andrea Linton Padilla and Gabriel Aquiles González Ruiz" data-es="José Darío Pereira Benítez, Eduardo Santana Castellón, Tunuari Roberto Chávez González, Lourdes Andrea Linton Padilla y Gabriel Aquiles González Ruiz">José Darío Pereira Benítez, Eduardo Santana Castellón, Tunuari Roberto Chávez González, Lourdes Andrea Linton Padilla and Gabriel Aquiles González Ruiz</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 107–132</span><span class="bk-ch-size" data-en="26 pp" data-es="26 págs.">26 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras" data-es="Knowledge born of pain: testimonies and proposals of the searching mothers">Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-02-saberes-nacidos-del-dolor.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-02-saberes-nacidos-del-dolor.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) &#x27;Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras&#x27; [Knowledge born of pain: testimonies and proposals of the searching mothers], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 107–132." data-es="Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A. y González Ruiz, G. A. (2024) &#x27;Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 107–132.">Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) 'Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras' [Knowledge born of pain: testimonies and proposals of the searching mothers], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 107–132.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="3" data-find="las madres buscadoras hacen ciencia ciudadana searching mothers (madres buscadoras) do citizen science eduardo santana tunuari roberto chávez gonzález lourdes andrea linton padilla gabriel aquiles gonzález ruiz">
        <summary class="bk-ch-head">
          <span class="bk-num">03</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Searching mothers (madres buscadoras) do citizen science" data-es="Las madres buscadoras hacen ciencia ciudadana">Searching mothers (madres buscadoras) do citizen science</span><span class="bk-ch-who" data-en="Eduardo Santana, Tunuari Roberto Chávez González, Lourdes Andrea Linton Padilla and Gabriel Aquiles González Ruiz" data-es="Eduardo Santana, Tunuari Roberto Chávez González, Lourdes Andrea Linton Padilla y Gabriel Aquiles González Ruiz">Eduardo Santana, Tunuari Roberto Chávez González, Lourdes Andrea Linton Padilla and Gabriel Aquiles González Ruiz</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 133–172</span><span class="bk-ch-size" data-en="40 pp" data-es="40 págs.">40 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Las madres buscadoras hacen ciencia ciudadana" data-es="Searching mothers (madres buscadoras) do citizen science">Las madres buscadoras hacen ciencia ciudadana</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-03-madres-buscadoras-ciencia-ciudadana.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-03-madres-buscadoras-ciencia-ciudadana.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Santana, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) &#x27;Las madres buscadoras hacen ciencia ciudadana&#x27; [Searching mothers (madres buscadoras) do citizen science], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 133–172." data-es="Santana, E., Chávez González, T. R., Linton Padilla, L. A. y González Ruiz, G. A. (2024) &#x27;Las madres buscadoras hacen ciencia ciudadana&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 133–172.">Santana, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) 'Las madres buscadoras hacen ciencia ciudadana' [Searching mothers (madres buscadoras) do citizen science], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 133–172.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p2"><span class="bk-part-name" data-en="General framing" data-es="Planteamiento general">General framing</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="4" data-find="experimentación forense: la historia de un proyecto forensic experimentation: the story of a project cobupej">
        <summary class="bk-ch-head">
          <span class="bk-num">04</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Forensic experimentation: the story of a project" data-es="Experimentación forense: la historia de un proyecto">Forensic experimentation: the story of a project</span><span class="bk-ch-who" data-en="COBUPEJ" data-es="COBUPEJ">COBUPEJ</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 173–196</span><span class="bk-ch-size" data-en="24 pp" data-es="24 págs.">24 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Experimentación forense: la historia de un proyecto" data-es="Forensic experimentation: the story of a project">Experimentación forense: la historia de un proyecto</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-04-experimentacion-forense-historia-proyecto.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-04-experimentacion-forense-historia-proyecto.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ) (2024) &#x27;Experimentación forense: la historia de un proyecto&#x27; [Forensic experimentation: the story of a project], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 173–196." data-es="Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ) (2024) &#x27;Experimentación forense: la historia de un proyecto&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 173–196.">Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ) (2024) 'Experimentación forense: la historia de un proyecto' [Forensic experimentation: the story of a project], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 173–196.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p3"><span class="bk-part-name" data-en="Climate" data-es="Clima">Climate</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="5" data-find="sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons josé darío pereira benítez luz adriana vizcaíno rodríguez">
        <summary class="bk-ch-head">
          <span class="bk-num">05</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons" data-es="Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas">Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons</span><span class="bk-ch-who" data-en="José Darío Pereira Benítez and Luz Adriana Vizcaíno Rodríguez" data-es="José Darío Pereira Benítez y Luz Adriana Vizcaíno Rodríguez">José Darío Pereira Benítez and Luz Adriana Vizcaíno Rodríguez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 197–228</span><span class="bk-ch-size" data-en="32 pp" data-es="32 págs.">32 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas" data-es="Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons">Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-05-sentir-el-viento-mirar-al-cielo.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-05-sentir-el-viento-mirar-al-cielo.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Pereira Benítez, J. D. and Vizcaíno Rodríguez, L. A. (2024) &#x27;Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas&#x27; [Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 197–228." data-es="Pereira Benítez, J. D. y Vizcaíno Rodríguez, L. A. (2024) &#x27;Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 197–228.">Pereira Benítez, J. D. and Vizcaíno Rodríguez, L. A. (2024) 'Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas' [Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 197–228.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p4"><span class="bk-part-name" data-en="Geophysics" data-es="Geofísica">Geophysics</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="6" data-find="observación forense experimental utilizando técnicas de prospección geofísica de alta resolución experimental forensic observation using high-resolution geophysical prospecting techniques anna caccavari garza martín cárdenas soto gerardo cifuentes nava david escobedo zenil josé antonio martínez gonzález jesús sánchez gonzález">
        <summary class="bk-ch-head">
          <span class="bk-num">06</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Experimental forensic observation using high-resolution geophysical prospecting techniques" data-es="Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución">Experimental forensic observation using high-resolution geophysical prospecting techniques</span><span class="bk-ch-who" data-en="Anna Caccavari Garza, Martín Cárdenas Soto, Gerardo Cifuentes Nava, David Escobedo Zenil, José Antonio Martínez González and Jesús Sánchez González" data-es="Anna Caccavari Garza, Martín Cárdenas Soto, Gerardo Cifuentes Nava, David Escobedo Zenil, José Antonio Martínez González y Jesús Sánchez González">Anna Caccavari Garza, Martín Cárdenas Soto, Gerardo Cifuentes Nava, David Escobedo Zenil, José Antonio Martínez González and Jesús Sánchez González</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 229–268</span><span class="bk-ch-size" data-en="40 pp" data-es="40 págs.">40 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución" data-es="Experimental forensic observation using high-resolution geophysical prospecting techniques">Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-06-observacion-forense-experimental-geofisica.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-06-observacion-forense-experimental-geofisica.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A. and Sánchez González, J. (2024) &#x27;Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución&#x27; [Experimental forensic observation using high-resolution geophysical prospecting techniques], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 229–268." data-es="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A. y Sánchez González, J. (2024) &#x27;Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 229–268.">Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A. and Sánchez González, J. (2024) 'Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución' [Experimental forensic observation using high-resolution geophysical prospecting techniques], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 229–268.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="7" data-find="una descarga eléctrica te puede revivir, creemos que también te puede encontrar. geofísica aplicada an electric shock can revive you; we believe it can also find you. applied geophysics uriel gutiérrez mendiola adán gonzález nisino ciclos gip">
        <summary class="bk-ch-head">
          <span class="bk-num">07</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="An electric shock can revive you; we believe it can also find you. Applied geophysics" data-es="Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada">An electric shock can revive you; we believe it can also find you. Applied geophysics</span><span class="bk-ch-who" data-en="Uriel Gutiérrez Mendiola, Adán González Nisino and Ciclos GIP" data-es="Uriel Gutiérrez Mendiola, Adán González Nisino y Ciclos GIP">Uriel Gutiérrez Mendiola, Adán González Nisino and Ciclos GIP</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 269–288</span><span class="bk-ch-size" data-en="20 pp" data-es="20 págs.">20 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada" data-es="An electric shock can revive you; we believe it can also find you. Applied geophysics">Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-07-descarga-electrica-geofisica-aplicada.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-07-descarga-electrica-geofisica-aplicada.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Gutiérrez Mendiola, U., González Nisino, A. and Ciclos GIP (2024) &#x27;Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada&#x27; [An electric shock can revive you; we believe it can also find you. Applied geophysics], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 269–288." data-es="Gutiérrez Mendiola, U., González Nisino, A. y Ciclos GIP (2024) &#x27;Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 269–288.">Gutiérrez Mendiola, U., González Nisino, A. and Ciclos GIP (2024) 'Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada' [An electric shock can revive you; we believe it can also find you. Applied geophysics], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 269–288.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="8" data-find="reflejos de una búsqueda: el uso del radar de penetración terrestre (gpr) para la detección de inhumaciones clandestinas reflections of a search: the use of ground-penetrating radar (gpr) for the detection of clandestine burials melina gil meza uriel gutiérrez mendiola dorian quezada esparza">
        <summary class="bk-ch-head">
          <span class="bk-num">08</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials" data-es="Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas">Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials</span><span class="bk-ch-who" data-en="Melina Gil Meza, Uriel Gutiérrez Mendiola and Dorian Quezada Esparza" data-es="Melina Gil Meza, Uriel Gutiérrez Mendiola y Dorian Quezada Esparza">Melina Gil Meza, Uriel Gutiérrez Mendiola and Dorian Quezada Esparza</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 289–322</span><span class="bk-ch-size" data-en="34 pp" data-es="34 págs.">34 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas" data-es="Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials">Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-08-reflejos-de-una-busqueda-gpr.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-08-reflejos-de-una-busqueda-gpr.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Gil Meza, M., Gutiérrez Mendiola, U. and Quezada Esparza, D. (2024) &#x27;Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas&#x27; [Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 289–322." data-es="Gil Meza, M., Gutiérrez Mendiola, U. y Quezada Esparza, D. (2024) &#x27;Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 289–322.">Gil Meza, M., Gutiérrez Mendiola, U. and Quezada Esparza, D. (2024) 'Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas' [Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 289–322.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p5"><span class="bk-part-name" data-en="Remote sensing" data-es="Percepción remota">Remote sensing</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="9" data-find="morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves ana josselinne alegre mondragón josé luis silván cárdenas">
        <summary class="bk-ch-head">
          <span class="bk-num">09</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves" data-es="Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas">Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves</span><span class="bk-ch-who" data-en="Ana Josselinne Alegre Mondragón and José Luis Silván Cárdenas" data-es="Ana Josselinne Alegre Mondragón y José Luis Silván Cárdenas">Ana Josselinne Alegre Mondragón and José Luis Silván Cárdenas</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 323–354</span><span class="bk-ch-size" data-en="32 pp" data-es="32 págs.">32 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas" data-es="Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves">Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-09-morfologia-terreno-fotogrametria-drones.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-09-morfologia-terreno-fotogrametria-drones.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Alegre Mondragón, A. J. and Silván Cárdenas, J. L. (2024) &#x27;Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas&#x27; [Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 323–354." data-es="Alegre Mondragón, A. J. y Silván Cárdenas, J. L. (2024) &#x27;Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 323–354.">Alegre Mondragón, A. J. and Silván Cárdenas, J. L. (2024) 'Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas' [Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 323–354.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="10" data-find="diseño y aplicación de índices espectrales para la detección de fosas clandestinas design and application of spectral indices for the detection of clandestine graves josé luis silván cárdenas anna josselinne alegre mondragón edgar daniel ramírez aceves david rogelio campos cornejo maximiano bautista andalón">
        <summary class="bk-ch-head">
          <span class="bk-num">10</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Design and application of spectral indices for the detection of clandestine graves" data-es="Diseño y aplicación de índices espectrales para la detección de fosas clandestinas">Design and application of spectral indices for the detection of clandestine graves</span><span class="bk-ch-who" data-en="José Luis Silván Cárdenas, Anna Josselinne Alegre Mondragón, Edgar Daniel Ramírez Aceves, David Rogelio Campos Cornejo and Maximiano Bautista Andalón" data-es="José Luis Silván Cárdenas, Anna Josselinne Alegre Mondragón, Edgar Daniel Ramírez Aceves, David Rogelio Campos Cornejo y Maximiano Bautista Andalón">José Luis Silván Cárdenas, Anna Josselinne Alegre Mondragón, Edgar Daniel Ramírez Aceves, David Rogelio Campos Cornejo and Maximiano Bautista Andalón</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 355–392</span><span class="bk-ch-size" data-en="38 pp" data-es="38 págs.">38 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Diseño y aplicación de índices espectrales para la detección de fosas clandestinas" data-es="Design and application of spectral indices for the detection of clandestine graves">Diseño y aplicación de índices espectrales para la detección de fosas clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-10-indices-espectrales-deteccion-fosas.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-10-indices-espectrales-deteccion-fosas.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R. and Bautista Andalón, M. (2024) &#x27;Diseño y aplicación de índices espectrales para la detección de fosas clandestinas&#x27; [Design and application of spectral indices for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 355–392." data-es="Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R. y Bautista Andalón, M. (2024) &#x27;Diseño y aplicación de índices espectrales para la detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 355–392.">Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R. and Bautista Andalón, M. (2024) 'Diseño y aplicación de índices espectrales para la detección de fosas clandestinas' [Design and application of spectral indices for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 355–392.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="11" data-find="el calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica the warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera sergio alberto quezada godinez andrea ponce chávez josé luis silván cárdenas tunuari roberto chávez gonzález">
        <summary class="bk-ch-head">
          <span class="bk-num">11</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera" data-es="El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica">The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera</span><span class="bk-ch-who" data-en="Sergio Alberto Quezada Godinez, Andrea Ponce Chávez, José Luis Silván Cárdenas and Tunuari Roberto Chávez González" data-es="Sergio Alberto Quezada Godinez, Andrea Ponce Chávez, José Luis Silván Cárdenas y Tunuari Roberto Chávez González">Sergio Alberto Quezada Godinez, Andrea Ponce Chávez, José Luis Silván Cárdenas and Tunuari Roberto Chávez González</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 393–430</span><span class="bk-ch-size" data-en="38 pp" data-es="38 págs.">38 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica" data-es="The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera">El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-11-calor-personas-que-nos-faltan-termografia.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-11-calor-personas-que-nos-faltan-termografia.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L. and Chávez González, T. R. (2024) &#x27;El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica&#x27; [The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 393–430." data-es="Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L. y Chávez González, T. R. (2024) &#x27;El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 393–430.">Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L. and Chávez González, T. R. (2024) 'El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica' [The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 393–430.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p6"><span class="bk-part-name" data-en="Chemistry and biology" data-es="Química y biología">Chemistry and biology</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="12" data-find="desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites enrique martin ortega higareda sonia citlalli saucedo aguilar tunuari roberto chávez gonzález luis manuel martínez rivera">
        <summary class="bk-ch-head">
          <span class="bk-num">12</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites" data-es="Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina">Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites</span><span class="bk-ch-who" data-en="Enrique Martin Ortega Higareda, Sonia Citlalli Saucedo Aguilar, Tunuari Roberto Chávez González and Luis Manuel Martínez Rivera" data-es="Enrique Martin Ortega Higareda, Sonia Citlalli Saucedo Aguilar, Tunuari Roberto Chávez González y Luis Manuel Martínez Rivera">Enrique Martin Ortega Higareda, Sonia Citlalli Saucedo Aguilar, Tunuari Roberto Chávez González and Luis Manuel Martínez Rivera</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 431–490</span><span class="bk-ch-size" data-en="60 pp" data-es="60 págs.">60 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina" data-es="Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites">Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-12-desenterrando-la-verdad-firma-quimica-suelo.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-12-desenterrando-la-verdad-firma-quimica-suelo.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R. and Martínez Rivera, L. M. (2024) &#x27;Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina&#x27; [Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 431–490." data-es="Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R. y Martínez Rivera, L. M. (2024) &#x27;Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 431–490.">Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R. and Martínez Rivera, L. M. (2024) 'Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina' [Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 431–490.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="13" data-find="la vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas life after life: forensic botany applied to the study and detection of clandestine graves ramón cuevas guzmán maría l. baca cruz josé guadalupe robles estrada fátima yazmin salcedo garcía melina gil meza">
        <summary class="bk-ch-head">
          <span class="bk-num">13</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Life after life: forensic botany applied to the study and detection of clandestine graves" data-es="La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas">Life after life: forensic botany applied to the study and detection of clandestine graves</span><span class="bk-ch-who" data-en="Ramón Cuevas Guzmán, María L. Baca Cruz, José Guadalupe Robles Estrada, Fátima Yazmin Salcedo García and Melina Gil Meza" data-es="Ramón Cuevas Guzmán, María L. Baca Cruz, José Guadalupe Robles Estrada, Fátima Yazmin Salcedo García y Melina Gil Meza">Ramón Cuevas Guzmán, María L. Baca Cruz, José Guadalupe Robles Estrada, Fátima Yazmin Salcedo García and Melina Gil Meza</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 491–536</span><span class="bk-ch-size" data-en="46 pp" data-es="46 págs.">46 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas" data-es="Life after life: forensic botany applied to the study and detection of clandestine graves">La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-13-vida-despues-de-la-vida-botanica-forense.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-13-vida-despues-de-la-vida-botanica-forense.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y. and Gil Meza, M. (2024) &#x27;La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas&#x27; [Life after life: forensic botany applied to the study and detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 491–536." data-es="Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y. y Gil Meza, M. (2024) &#x27;La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 491–536.">Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y. and Gil Meza, M. (2024) 'La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas' [Life after life: forensic botany applied to the study and detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 491–536.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="14" data-find="¿quiénes son los primeros en detectar una inhumación clandestina? entomología forense: los insectos y su relación con las fosas clandestinas who are the first to detect a clandestine burial? forensic entomology: insects and their relationship with clandestine graves jessica berenice lópez caro lizbeth g. romero aguilar josé l. navarrete heredia maría l. baca cruz">
        <summary class="bk-ch-head">
          <span class="bk-num">14</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves" data-es="¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas">Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves</span><span class="bk-ch-who" data-en="Jessica Berenice López Caro, Lizbeth G. Romero Aguilar, José L. Navarrete Heredia and María L. Baca Cruz" data-es="Jessica Berenice López Caro, Lizbeth G. Romero Aguilar, José L. Navarrete Heredia y María L. Baca Cruz">Jessica Berenice López Caro, Lizbeth G. Romero Aguilar, José L. Navarrete Heredia and María L. Baca Cruz</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 537–576</span><span class="bk-ch-size" data-en="40 pp" data-es="40 págs.">40 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas" data-es="Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves">¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-14-entomologia-forense-insectos-fosas.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-14-entomologia-forense-insectos-fosas.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L. and Baca Cruz, M. L. (2024) &#x27;¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas&#x27; [Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 537–576." data-es="López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L. y Baca Cruz, M. L. (2024) &#x27;¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 537–576.">López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L. and Baca Cruz, M. L. (2024) '¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas' [Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 537–576.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p7"><span class="bk-part-name" data-en="Taphonomy" data-es="Tafonomía">Taphonomy</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="15" data-find="análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval dalia nonatzin miranda díaz">
        <summary class="bk-ch-head">
          <span class="bk-num">15</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval" data-es="Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem">Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval</span><span class="bk-ch-who" data-en="Dalia Nonatzin Miranda Díaz" data-es="Dalia Nonatzin Miranda Díaz">Dalia Nonatzin Miranda Díaz</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 577–600</span><span class="bk-ch-size" data-en="24 pp" data-es="24 págs.">24 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem" data-es="Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval">Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-15-analisis-tafonomico-comparativo.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-15-analisis-tafonomico-comparativo.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Miranda Díaz, D. N. (2024) &#x27;Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem&#x27; [Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 577–600." data-es="Miranda Díaz, D. N. (2024) &#x27;Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 577–600.">Miranda Díaz, D. N. (2024) 'Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem' [Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 577–600.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p8"><span class="bk-part-name" data-en="Forensic education" data-es="Educación forense">Forensic education</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="16" data-find="simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la licenciatura en ciencias forenses en el proyecto de vinculación entre la cobupej y la universidad de guadalajara simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of forensic science undergraduate students in the collaboration project between cobupej and the university of guadalajara denisse ayala hernández alma cristina padilla de anda teresita de jesús bustamante flores">
        <summary class="bk-ch-head">
          <span class="bk-num">16</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara" data-es="Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara">Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara</span><span class="bk-ch-who" data-en="Denisse Ayala Hernández, Alma Cristina Padilla de Anda and Teresita de Jesús Bustamante Flores" data-es="Denisse Ayala Hernández, Alma Cristina Padilla de Anda y Teresita de Jesús Bustamante Flores">Denisse Ayala Hernández, Alma Cristina Padilla de Anda and Teresita de Jesús Bustamante Flores</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 601–632</span><span class="bk-ch-size" data-en="32 pp" data-es="32 págs.">32 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara" data-es="Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara">Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-16-simulacion-fosas-educacion-forense.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-16-simulacion-fosas-educacion-forense.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ayala Hernández, D., Padilla de Anda, A. C. and Bustamante Flores, T. de J. (2024) &#x27;Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara&#x27; [Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 601–632." data-es="Ayala Hernández, D., Padilla de Anda, A. C. y Bustamante Flores, T. de J. (2024) &#x27;Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 601–632.">Ayala Hernández, D., Padilla de Anda, A. C. and Bustamante Flores, T. de J. (2024) 'Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara' [Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 601–632.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="p9"><span class="bk-part-name" data-en="Synthesis" data-es="Síntesis">Synthesis</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="17" data-find="interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives tunuari roberto chávez gonzález enrique josé jardel peláez sergio alberto quezada godinez">
        <summary class="bk-ch-head">
          <span class="bk-num">17</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives" data-es="Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas">Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives</span><span class="bk-ch-who" data-en="Tunuari Roberto Chávez González, Enrique José Jardel Peláez and Sergio Alberto Quezada Godinez" data-es="Tunuari Roberto Chávez González, Enrique José Jardel Peláez y Sergio Alberto Quezada Godinez">Tunuari Roberto Chávez González, Enrique José Jardel Peláez and Sergio Alberto Quezada Godinez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 633–666</span><span class="bk-ch-size" data-en="36 pp" data-es="36 págs.">36 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas" data-es="Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives">Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol1/cap-17-interpretar-la-naturaleza-sintesis.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/cap-17-interpretar-la-naturaleza-sintesis.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Chávez González, T. R., Jardel Peláez, E. J. and Quezada Godinez, S. A. (2024) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas&#x27; [Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 633–666." data-es="Chávez González, T. R., Jardel Peláez, E. J. y Quezada Godinez, S. A. (2024) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 633–666.">Chávez González, T. R., Jardel Peláez, E. J. and Quezada Godinez, S. A. (2024) 'Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas' [Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 633–666.</p>
          </div>
        </div>
      </details>
        <div class="bk-empty" hidden data-en="No chapters match that search." data-es="Ningún capítulo coincide con esa búsqueda.">No chapters match that search.</div>
      </div>
        </div>
      </details>

      <details class="bk-how">
        <summary class="bk-how-title">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21c3-4 6-2 9-6"/><path d="M9 9h6"/><path d="M9 13h4"/><path d="M5 3h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 3V5a2 2 0 0 1 1-2z"/></svg>
          <span data-en="How to cite" data-es="Cómo citar">How to cite</span>
          <svg class="bk-how-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
        </summary>
        <div class="bk-how-grid">
          <div class="bk-how-item">
            <div class="bk-cite-label"><span data-en="The whole volume" data-es="El volumen completo">The whole volume</span><button type="button" class="bk-copy" data-copy-whole data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H., Chávez González, T. R. and Silván Cárdenas, J. L. (eds.) (2024) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo." data-es="Ávila Barrientos, V. H., Chávez González, T. R. y Silván Cárdenas, J. L. (eds.) (2024) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo.">Ávila Barrientos, V. H., Chávez González, T. R. and Silván Cárdenas, J. L. (eds.) (2024) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo.</p>
          </div>
        </div>
      </details>
      </div>
      </div>

      <!-- VOLUME 2 -->
      <div class="bk-vol" id="volume-2" data-total="15">
      <div class="bk-pill">
        <article class="pub-card pub-card-featured bk-pill-book">
          <div class="pub-card-inner">
            <div class="pub-card-text">
              <div class="pub-card-topline">
                <span class="pub-emoji">📘</span>
                <span class="pub-pill" data-en="VOLUME 2" data-es="VOLUMEN 2">VOLUME 2</span>
                <span class="bk-new" data-en="New · December 2026" data-es="Nuevo · diciembre de 2026">New · December 2026</span>
              </div>
              <h3 class="pub-item-title" data-en="Territorial suitability for burial: landscapes before the grave" data-es="Aptitud territorial para inhumación, paisajes de antes de la fosa">Territorial suitability for burial: landscapes before the grave</h3>
              <p class="bk-series-line" data-en="Interpreting Nature to Locate Those We Are Missing · Volume 2" data-es="Interpretar la naturaleza para encontrar a quienes nos faltan · Volumen 2">Interpreting Nature to Locate Those We Are Missing · Volume 2</p>
              <p class="pub-meta" data-en="Gobierno de Jalisco &amp; CentroGeo · 2026 · ISBN: 978-607-59992-8-9" data-es="Gobierno de Jalisco y CentroGeo · 2026 · ISBN: 978-607-59992-8-9">Gobierno de Jalisco &amp; CentroGeo · 2026 · ISBN: 978-607-59992-8-9</p>
              <p class="pub-desc" data-en="The second volume reads the land before the grave: landscapes, soils, relief and territorial suitability models that guide where to search, the cases where these methods helped find people, and what universities and public policy owe to the search." data-es="El segundo volumen lee el territorio antes de la fosa: paisajes, suelos, relieve y modelos de aptitud territorial que orientan dónde buscar, los casos en que estos métodos ayudaron a encontrar personas, y lo que la universidad y la política pública deben a la búsqueda.">The second volume reads the land before the grave: landscapes, soils, relief and territorial suitability models that guide where to search, the cases where these methods helped find people, and what universities and public policy owe to the search.</p>
            </div>
            <div class="pub-card-media bk-cover-flat">
              <img src="/images/libro-vol2-cover-web.jpg" alt="Cover of volume 2: Aptitud territorial para inhumación, paisajes de antes de la fosa" width="1000" height="1000" loading="lazy">
            </div>
          </div>
        </article>
      <details class="bk-wrap">
        <summary class="bk-bar">
          <span class="bk-bar-main">
            <span class="bk-bar-title" data-en="Chapter downloads" data-es="Descarga de capítulos">Chapter downloads</span>
            <span class="bk-bar-meta">
              <span class="fxb">{</span><span class="bk-stats" data-en="15 chapters · free download" data-es="15 capítulos · descarga gratuita">15 chapters · free download</span><span class="fxb">}</span>
              <span class="bk-bar-cta" data-en="Click here" data-es="Haz clic aquí">Click here</span>
            </span>
            <svg class="bk-bar-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
          </span>
          <span class="bk-bar-hint" data-en="Every chapter can be opened in the browser or downloaded as a PDF. The chapters are in Spanish." data-es="Cada capítulo puede abrirse en el navegador o descargarse en PDF.">Every chapter can be opened in the browser or downloaded as a PDF. The chapters are in Spanish.</span>
        </summary>
        <div class="bk-wrap-body">
      <div class="bk-tools">
        <div class="bk-search-wrap">
          <svg class="bk-search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" class="bk-search" autocomplete="off" data-ph-en="Filter by title, author or topic…" data-ph-es="Filtrar por título, autoría o tema…">
        </div>
        <button type="button" class="bk-btn bk-toggle-all" data-en="Expand all" data-es="Abrir todo">Expand all</button>
        <span class="bk-count"></span>
      </div>
      <div class="bk-list">
      <div class="bk-part" data-part="v2p1"><span class="bk-part-name" data-en="Coming home through scientific research" data-es="El regreso a casa a partir de la investigación científica">Coming home through scientific research</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="1" data-find="donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas where the land revealed the absences: real cases of forensic search for disappeared persons víctor hugo ávila barrientos y alejandro axel rivera martínez">
        <summary class="bk-ch-head">
          <span class="bk-num">01</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Where the land revealed the absences: real cases of forensic search for disappeared persons" data-es="Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas">Where the land revealed the absences: real cases of forensic search for disappeared persons</span><span class="bk-ch-who" data-en="Víctor Hugo Ávila Barrientos and Alejandro Axel Rivera Martínez" data-es="Víctor Hugo Ávila Barrientos y Alejandro Axel Rivera Martínez">Víctor Hugo Ávila Barrientos and Alejandro Axel Rivera Martínez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 31–63</span><span class="bk-ch-size" data-en="35 pp" data-es="35 págs.">35 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas" data-es="Where the land revealed the absences: real cases of forensic search for disappeared persons">Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-01-donde-el-territorio-revelo-las-ausencias.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-01-donde-el-territorio-revelo-las-ausencias.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H. and Rivera Martínez, A. A. (2026) &#x27;Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas&#x27; [Where the land revealed the absences: real cases of forensic search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 31–63." data-es="Ávila Barrientos, V. H. y Rivera Martínez, A. A. (2026) &#x27;Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 31–63.">Ávila Barrientos, V. H. and Rivera Martínez, A. A. (2026) 'Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas' [Where the land revealed the absences: real cases of forensic search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 31–63.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v2p2"><span class="bk-part-name" data-en="The coordinators’ overview" data-es="Planteamiento general de los coordinadores">The coordinators’ overview</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="2" data-find="interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en jalisco interpreting nature to find those we are missing: how science and public policy come together in jalisco víctor hugo ávila barrientos">
        <summary class="bk-ch-head">
          <span class="bk-num">02</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Interpreting nature to find those we are missing: how science and public policy come together in Jalisco" data-es="Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco">Interpreting nature to find those we are missing: how science and public policy come together in Jalisco</span><span class="bk-ch-who" data-en="Víctor Hugo Ávila Barrientos" data-es="Víctor Hugo Ávila Barrientos">Víctor Hugo Ávila Barrientos</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 69–76</span><span class="bk-ch-size" data-en="10 pp" data-es="10 págs.">10 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco" data-es="Interpreting nature to find those we are missing: how science and public policy come together in Jalisco">Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-02-ciencia-y-politica-publica-jalisco.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-02-ciencia-y-politica-publica-jalisco.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H. (2026) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco&#x27; [Interpreting nature to find those we are missing: how science and public policy come together in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 69–76." data-es="Ávila Barrientos, V. H. (2026) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 69–76.">Ávila Barrientos, V. H. (2026) 'Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco' [Interpreting nature to find those we are missing: how science and public policy come together in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 69–76.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="3" data-find="la sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda physical, biological and human synergy at work to reintegrate life: territorial suitability for search tunuari roberto chávez gonzález">
        <summary class="bk-ch-head">
          <span class="bk-num">03</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Physical, biological and human synergy at work to reintegrate life: territorial suitability for search" data-es="La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda">Physical, biological and human synergy at work to reintegrate life: territorial suitability for search</span><span class="bk-ch-who" data-en="Tunuari Roberto Chávez González" data-es="Tunuari Roberto Chávez González">Tunuari Roberto Chávez González</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 81–103</span><span class="bk-ch-size" data-en="25 pp" data-es="25 págs.">25 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda" data-es="Physical, biological and human synergy at work to reintegrate life: territorial suitability for search">La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-03-sinergia-aptitud-territorial-busqueda.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-03-sinergia-aptitud-territorial-busqueda.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Chávez González, T. R. (2026) &#x27;La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda&#x27; [Physical, biological and human synergy at work to reintegrate life: territorial suitability for search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 81–103." data-es="Chávez González, T. R. (2026) &#x27;La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 81–103.">Chávez González, T. R. (2026) 'La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda' [Physical, biological and human synergy at work to reintegrate life: territorial suitability for search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 81–103.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="4" data-find="avances en las probabilidades para encontrar fosas clandestinas advances in the probability of finding clandestine graves josé luis silván cárdenas">
        <summary class="bk-ch-head">
          <span class="bk-num">04</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Advances in the probability of finding clandestine graves" data-es="Avances en las probabilidades para encontrar fosas clandestinas">Advances in the probability of finding clandestine graves</span><span class="bk-ch-who" data-en="José Luis Silván Cárdenas" data-es="José Luis Silván Cárdenas">José Luis Silván Cárdenas</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 107–115</span><span class="bk-ch-size" data-en="11 pp" data-es="11 págs.">11 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Avances en las probabilidades para encontrar fosas clandestinas" data-es="Advances in the probability of finding clandestine graves">Avances en las probabilidades para encontrar fosas clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-04-probabilidades-fosas-clandestinas.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-04-probabilidades-fosas-clandestinas.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L. (2026) &#x27;Avances en las probabilidades para encontrar fosas clandestinas&#x27; [Advances in the probability of finding clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 107–115." data-es="Silván Cárdenas, J. L. (2026) &#x27;Avances en las probabilidades para encontrar fosas clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 107–115.">Silván Cárdenas, J. L. (2026) 'Avances en las probabilidades para encontrar fosas clandestinas' [Advances in the probability of finding clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 107–115.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="5" data-find="de un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda from a local effort to a global project: families’ knowledge at the centre of the search miguel moctezuma y maría del carmen meza ponce">
        <summary class="bk-ch-head">
          <span class="bk-num">05</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="From a local effort to a global project: families’ knowledge at the centre of the search" data-es="De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda">From a local effort to a global project: families’ knowledge at the centre of the search</span><span class="bk-ch-who" data-en="Miguel Moctezuma and María del Carmen Meza Ponce" data-es="Miguel Moctezuma y María del Carmen Meza Ponce">Miguel Moctezuma and María del Carmen Meza Ponce</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 119–127</span><span class="bk-ch-size" data-en="11 pp" data-es="11 págs.">11 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda" data-es="From a local effort to a global project: families’ knowledge at the centre of the search">De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-05-de-un-esfuerzo-local-a-un-proyecto-global.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-05-de-un-esfuerzo-local-a-un-proyecto-global.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Moctezuma, M. and Meza Ponce, M. C. (2026) &#x27;De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda&#x27; [From a local effort to a global project: families’ knowledge at the centre of the search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 119–127." data-es="Moctezuma, M. y Meza Ponce, M. C. (2026) &#x27;De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 119–127.">Moctezuma, M. and Meza Ponce, M. C. (2026) 'De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda' [From a local effort to a global project: families’ knowledge at the centre of the search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 119–127.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="6" data-find="los museos universitarios y la búsqueda de personas desaparecidas university museums and the search for disappeared persons eduardo santana castellón">
        <summary class="bk-ch-head">
          <span class="bk-num">06</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="University museums and the search for disappeared persons" data-es="Los museos universitarios y la búsqueda de personas desaparecidas">University museums and the search for disappeared persons</span><span class="bk-ch-who" data-en="Eduardo Santana Castellón" data-es="Eduardo Santana Castellón">Eduardo Santana Castellón</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 131–144</span><span class="bk-ch-size" data-en="16 pp" data-es="16 págs.">16 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Los museos universitarios y la búsqueda de personas desaparecidas" data-es="University museums and the search for disappeared persons">Los museos universitarios y la búsqueda de personas desaparecidas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-06-museos-universitarios-busqueda.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-06-museos-universitarios-busqueda.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Santana Castellón, E. (2026) &#x27;Los museos universitarios y la búsqueda de personas desaparecidas&#x27; [University museums and the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 131–144." data-es="Santana Castellón, E. (2026) &#x27;Los museos universitarios y la búsqueda de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 131–144.">Santana Castellón, E. (2026) 'Los museos universitarios y la búsqueda de personas desaparecidas' [University museums and the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 131–144.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v2p7"><span class="bk-part-name" data-en="Landscapes of clandestine burial" data-es="Paisajes de las inhumaciones clandestinas">Landscapes of clandestine burial</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="7" data-find="paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de guadalajara anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the guadalajara metropolitan area tania guadalupe rubio pérez, tunuari roberto chávez gonzález y david rogelio campos cornejo">
        <summary class="bk-ch-head">
          <span class="bk-num">07</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area" data-es="Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara">Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area</span><span class="bk-ch-who" data-en="Tania Guadalupe Rubio Pérez, Tunuari Roberto Chávez González and David Rogelio Campos Cornejo" data-es="Tania Guadalupe Rubio Pérez, Tunuari Roberto Chávez González y David Rogelio Campos Cornejo">Tania Guadalupe Rubio Pérez, Tunuari Roberto Chávez González and David Rogelio Campos Cornejo</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 153–178</span><span class="bk-ch-size" data-en="28 pp" data-es="28 págs.">28 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara" data-es="Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area">Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-07-paisaje-antropogenico.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-07-paisaje-antropogenico.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Rubio Pérez, T. G., Chávez González, T. R. and Campos Cornejo, D. R. (2026) &#x27;Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27; [Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 153–178." data-es="Rubio Pérez, T. G., Chávez González, T. R. y Campos Cornejo, D. R. (2026) &#x27;Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 153–178.">Rubio Pérez, T. G., Chávez González, T. R. and Campos Cornejo, D. R. (2026) 'Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara' [Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 153–178.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="8" data-find="paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de guadalajara geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the guadalajara metropolitan area tania guadalupe rubio pérez, perla julieta márquez martínez, tunuari roberto chávez gonzález y enrique josé jardel peláez">
        <summary class="bk-ch-head">
          <span class="bk-num">08</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area" data-es="Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara">Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area</span><span class="bk-ch-who" data-en="Tania Guadalupe Rubio Pérez, Perla Julieta Márquez Martínez, Tunuari Roberto Chávez González and Enrique José Jardel Peláez" data-es="Tania Guadalupe Rubio Pérez, Perla Julieta Márquez Martínez, Tunuari Roberto Chávez González y Enrique José Jardel Peláez">Tania Guadalupe Rubio Pérez, Perla Julieta Márquez Martínez, Tunuari Roberto Chávez González and Enrique José Jardel Peláez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 183–206</span><span class="bk-ch-size" data-en="26 pp" data-es="26 págs.">26 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara" data-es="Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area">Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-08-paisaje-geogenico.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-08-paisaje-geogenico.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R. and Jardel Peláez, E. J. (2026) &#x27;Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27; [Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 183–206." data-es="Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R. y Jardel Peláez, E. J. (2026) &#x27;Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 183–206.">Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R. and Jardel Peláez, E. J. (2026) 'Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara' [Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 183–206.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="9" data-find="espacio clandestino: ciencia geoespacial al servicio de la búsqueda de personas en méxico espacio clandestino: geospatial science in the service of the search for disappeared persons in mexico josé luis silván cárdenas y ana josselinne alegre mondragón">
        <summary class="bk-ch-head">
          <span class="bk-num">09</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico" data-es="Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México">Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico</span><span class="bk-ch-who" data-en="José Luis Silván Cárdenas and Ana Josselinne Alegre Mondragón" data-es="José Luis Silván Cárdenas y Ana Josselinne Alegre Mondragón">José Luis Silván Cárdenas and Ana Josselinne Alegre Mondragón</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 211–228</span><span class="bk-ch-size" data-en="20 pp" data-es="20 págs.">20 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México" data-es="Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico">Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-09-espacio-clandestino.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-09-espacio-clandestino.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L. and Alegre Mondragón, A. J. (2026) &#x27;Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México&#x27; [Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 211–228." data-es="Silván Cárdenas, J. L. y Alegre Mondragón, A. J. (2026) &#x27;Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 211–228.">Silván Cárdenas, J. L. and Alegre Mondragón, A. J. (2026) 'Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México' [Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 211–228.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v2p10"><span class="bk-part-name" data-en="Beyond the grave: society, universities and science in the face of disappearance" data-es="Más allá de la fosa: sociedad, universidad y ciencia frente a la desaparición">Beyond the grave: society, universities and science in the face of disappearance</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="10" data-find="el otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en méxico the other face of disappearance: women, searching and indirect victimisation in mexico mariela garfias y melina gil meza">
        <summary class="bk-ch-head">
          <span class="bk-num">10</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="The other face of disappearance: women, searching and indirect victimisation in Mexico" data-es="El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México">The other face of disappearance: women, searching and indirect victimisation in Mexico</span><span class="bk-ch-who" data-en="Mariela Garfias and Melina Gil Meza" data-es="Mariela Garfias y Melina Gil Meza">Mariela Garfias and Melina Gil Meza</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 235–245</span><span class="bk-ch-size" data-en="13 pp" data-es="13 págs.">13 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México" data-es="The other face of disappearance: women, searching and indirect victimisation in Mexico">El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-10-el-otro-rostro-de-la-desaparicion.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-10-el-otro-rostro-de-la-desaparicion.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Garfias, M. and Gil Meza, M. (2026) &#x27;El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México&#x27; [The other face of disappearance: women, searching and indirect victimisation in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 235–245." data-es="Garfias, M. y Gil Meza, M. (2026) &#x27;El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 235–245.">Garfias, M. and Gil Meza, M. (2026) 'El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México' [The other face of disappearance: women, searching and indirect victimisation in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 235–245.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="11" data-find="la ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública science in the face of absence: the socio-political task of the public university césar ruvalcaba gómez">
        <summary class="bk-ch-head">
          <span class="bk-num">11</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Science in the face of absence: the socio-political task of the public university" data-es="La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública">Science in the face of absence: the socio-political task of the public university</span><span class="bk-ch-who" data-en="César Ruvalcaba Gómez" data-es="César Ruvalcaba Gómez">César Ruvalcaba Gómez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 249–261</span><span class="bk-ch-size" data-en="15 pp" data-es="15 págs.">15 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública" data-es="Science in the face of absence: the socio-political task of the public university">La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-11-ciencia-frente-a-la-ausencia.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-11-ciencia-frente-a-la-ausencia.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ruvalcaba Gómez, C. (2026) &#x27;La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública&#x27; [Science in the face of absence: the socio-political task of the public university], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 249–261." data-es="Ruvalcaba Gómez, C. (2026) &#x27;La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 249–261.">Ruvalcaba Gómez, C. (2026) 'La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública' [Science in the face of absence: the socio-political task of the public university], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 249–261.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="12" data-find="cuerpos desechables: la política de la desaparición disposable bodies: the politics of disappearance alejandra maritza cartagena lópez">
        <summary class="bk-ch-head">
          <span class="bk-num">12</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Disposable bodies: the politics of disappearance" data-es="Cuerpos desechables: la política de la desaparición">Disposable bodies: the politics of disappearance</span><span class="bk-ch-who" data-en="Alejandra Maritza Cartagena López" data-es="Alejandra Maritza Cartagena López">Alejandra Maritza Cartagena López</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 265–275</span><span class="bk-ch-size" data-en="13 pp" data-es="13 págs.">13 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Cuerpos desechables: la política de la desaparición" data-es="Disposable bodies: the politics of disappearance">Cuerpos desechables: la política de la desaparición</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-12-cuerpos-desechables.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-12-cuerpos-desechables.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Cartagena López, A. M. (2026) &#x27;Cuerpos desechables: la política de la desaparición&#x27; [Disposable bodies: the politics of disappearance], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 265–275." data-es="Cartagena López, A. M. (2026) &#x27;Cuerpos desechables: la política de la desaparición&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 265–275.">Cartagena López, A. M. (2026) 'Cuerpos desechables: la política de la desaparición' [Disposable bodies: the politics of disappearance], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 265–275.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="13" data-find="las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes eduardo santana castellón, josé luis silván cárdenas, miguel moctezuma, ana luz caccavari garza y tunuari roberto chávez gonzález">
        <summary class="bk-ch-head">
          <span class="bk-num">13</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes" data-es="Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales">Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes</span><span class="bk-ch-who" data-en="Eduardo Santana Castellón, José Luis Silván Cárdenas, Miguel Moctezuma, Ana Luz Caccavari Garza and Tunuari Roberto Chávez González" data-es="Eduardo Santana Castellón, José Luis Silván Cárdenas, Miguel Moctezuma, Ana Luz Caccavari Garza y Tunuari Roberto Chávez González">Eduardo Santana Castellón, José Luis Silván Cárdenas, Miguel Moctezuma, Ana Luz Caccavari Garza and Tunuari Roberto Chávez González</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 279–299</span><span class="bk-ch-size" data-en="23 pp" data-es="23 págs.">23 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales" data-es="Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes">Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-13-universidades-publicas-ante-la-crisis.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-13-universidades-publicas-ante-la-crisis.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L. and Chávez González, T. R. (2026) &#x27;Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales&#x27; [Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 279–299." data-es="Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L. y Chávez González, T. R. (2026) &#x27;Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 279–299.">Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L. and Chávez González, T. R. (2026) 'Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales' [Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 279–299.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="14" data-find="la imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en méxico the pressing need for professionalisation and science in the search for disappeared persons in mexico kristyan felype luis navarro, esmeralda montserrat mora mora y tunuari roberto chávez gonzález">
        <summary class="bk-ch-head">
          <span class="bk-num">14</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="The pressing need for professionalisation and science in the search for disappeared persons in Mexico" data-es="La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México">The pressing need for professionalisation and science in the search for disappeared persons in Mexico</span><span class="bk-ch-who" data-en="Kristyan Felype Luis Navarro, Esmeralda Montserrat Mora Mora and Tunuari Roberto Chávez González" data-es="Kristyan Felype Luis Navarro, Esmeralda Montserrat Mora Mora y Tunuari Roberto Chávez González">Kristyan Felype Luis Navarro, Esmeralda Montserrat Mora Mora and Tunuari Roberto Chávez González</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 303–323</span><span class="bk-ch-size" data-en="23 pp" data-es="23 págs.">23 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México" data-es="The pressing need for professionalisation and science in the search for disappeared persons in Mexico">La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-14-profesionalizacion-y-ciencia-busqueda.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-14-profesionalizacion-y-ciencia-busqueda.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Luis Navarro, K. F., Mora Mora, E. M. and Chávez González, T. R. (2026) &#x27;La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México&#x27; [The pressing need for professionalisation and science in the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 303–323." data-es="Luis Navarro, K. F., Mora Mora, E. M. y Chávez González, T. R. (2026) &#x27;La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 303–323.">Luis Navarro, K. F., Mora Mora, E. M. and Chávez González, T. R. (2026) 'La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México' [The pressing need for professionalisation and science in the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 303–323.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="15" data-find="buscar hasta encontrar: voces desde los espacios de experimentación forense searching until we find: voices from the forensic experimentation sites construido a partir de un diálogo grabado en el cucba, universidad de guadalajara, el 22 de mayo de 2026">
        <summary class="bk-ch-head">
          <span class="bk-num">15</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Searching until we find: voices from the forensic experimentation sites" data-es="Buscar hasta encontrar: voces desde los espacios de experimentación forense">Searching until we find: voices from the forensic experimentation sites</span><span class="bk-ch-who" data-en="Built from a conversation recorded at CUCBA, University of Guadalajara, on 22 May 2026" data-es="Construido a partir de un diálogo grabado en el CUCBA, Universidad de Guadalajara, el 22 de mayo de 2026">Built from a conversation recorded at CUCBA, University of Guadalajara, on 22 May 2026</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 327–342</span><span class="bk-ch-size" data-en="18 pp" data-es="18 págs.">18 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Buscar hasta encontrar: voces desde los espacios de experimentación forense" data-es="Searching until we find: voices from the forensic experimentation sites">Buscar hasta encontrar: voces desde los espacios de experimentación forense</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/cap-15-buscar-hasta-encontrar-voces.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/cap-15-buscar-hasta-encontrar-voces.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="&#x27;Buscar hasta encontrar: voces desde los espacios de experimentación forense&#x27; [Searching until we find: voices from the forensic experimentation sites] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 327–342." data-es="&#x27;Buscar hasta encontrar: voces desde los espacios de experimentación forense&#x27; (2026), en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 327–342.">'Buscar hasta encontrar: voces desde los espacios de experimentación forense' [Searching until we find: voices from the forensic experimentation sites] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 327–342.</p>
          </div>
        </div>
      </details>
        <div class="bk-empty" hidden data-en="No chapters match that search." data-es="Ningún capítulo coincide con esa búsqueda.">No chapters match that search.</div>
      </div>
        </div>
      </details>
      <details class="bk-how">
        <summary class="bk-how-title">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21c3-4 6-2 9-6"/><path d="M9 9h6"/><path d="M9 13h4"/><path d="M5 3h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 3V5a2 2 0 0 1 1-2z"/></svg>
          <span data-en="How to cite" data-es="Cómo citar">How to cite</span>
          <svg class="bk-how-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
        </summary>
        <div class="bk-how-grid">
          <div class="bk-how-item">
            <div class="bk-cite-label"><span data-en="The whole volume" data-es="El volumen completo">The whole volume</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo." data-es="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. y Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo.">Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo.</p>
          </div>
        </div>
      </details>
      </div>
      </div>

      <!-- VOLUME 3 -->
      <div class="bk-vol" id="volume-3" data-total="17">
      <div class="bk-pill">
        <article class="pub-card pub-card-featured bk-pill-book">
          <div class="pub-card-inner">
            <div class="pub-card-text">
              <div class="pub-card-topline">
                <span class="pub-emoji">📘</span>
                <span class="pub-pill" data-en="VOLUME 3" data-es="VOLUMEN 3">VOLUME 3</span>
                <span class="bk-new" data-en="New · December 2026" data-es="Nuevo · diciembre de 2026">New · December 2026</span>
              </div>
              <h3 class="pub-item-title" data-en="Effects of burial on the landscape" data-es="Efectos de la inhumación en el paisaje">Effects of burial on the landscape</h3>
              <p class="bk-series-line" data-en="Interpreting Nature to Locate Those We Are Missing · Volume 3" data-es="Interpretar la naturaleza para encontrar a quienes nos faltan · Volumen 3">Interpreting Nature to Locate Those We Are Missing · Volume 3</p>
              <p class="pub-meta" data-en="Gobierno de Jalisco &amp; CentroGeo · 2026 · ISBN: 978-607-59992-9-6" data-es="Gobierno de Jalisco y CentroGeo · 2026 · ISBN: 978-607-59992-9-6">Gobierno de Jalisco &amp; CentroGeo · 2026 · ISBN: 978-607-59992-9-6</p>
              <p class="pub-desc" data-en="The third volume asks what changes, and what remains, after a clandestine burial: geophysics, LiDAR, multispectral, hyperspectral and thermal imagery, soil science, botany, entomology and experimental taphonomy across five forensic research plots in Jalisco." data-es="El tercer volumen pregunta qué cambia, y qué permanece, después de una inhumación clandestina: geofísica, LiDAR, imágenes multiespectrales, hiperespectrales y térmicas, ciencia del suelo, botánica, entomología y tafonomía experimental en cinco polígonos de investigación forense en Jalisco.">The third volume asks what changes, and what remains, after a clandestine burial: geophysics, LiDAR, multispectral, hyperspectral and thermal imagery, soil science, botany, entomology and experimental taphonomy across five forensic research plots in Jalisco.</p>
            </div>
            <div class="pub-card-media bk-cover-flat">
              <img src="/images/libro-vol3-cover-web.jpg" alt="Cover of volume 3: Efectos de la inhumación en el paisaje" width="1000" height="1000" loading="lazy">
            </div>
          </div>
        </article>
      <details class="bk-wrap">
        <summary class="bk-bar">
          <span class="bk-bar-main">
            <span class="bk-bar-title" data-en="Chapter downloads" data-es="Descarga de capítulos">Chapter downloads</span>
            <span class="bk-bar-meta">
              <span class="fxb">{</span><span class="bk-stats" data-en="17 chapters · free download" data-es="17 capítulos · descarga gratuita">17 chapters · free download</span><span class="fxb">}</span>
              <span class="bk-bar-cta" data-en="Click here" data-es="Haz clic aquí">Click here</span>
            </span>
            <svg class="bk-bar-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
          </span>
          <span class="bk-bar-hint" data-en="Every chapter can be opened in the browser or downloaded as a PDF. The chapters are in Spanish." data-es="Cada capítulo puede abrirse en el navegador o descargarse en PDF.">Every chapter can be opened in the browser or downloaded as a PDF. The chapters are in Spanish.</span>
        </summary>
        <div class="bk-wrap-body">
      <div class="bk-tools">
        <div class="bk-search-wrap">
          <svg class="bk-search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" class="bk-search" autocomplete="off" data-ph-en="Filter by title, author or topic…" data-ph-es="Filtrar por título, autoría o tema…">
        </div>
        <button type="button" class="bk-btn bk-toggle-all" data-en="Expand all" data-es="Abrir todo">Expand all</button>
        <span class="bk-count"></span>
      </div>
      <div class="bk-list">
      <div class="bk-part" data-part="v3p1"><span class="bk-part-name" data-en="The story of a project" data-es="Historia de un proyecto">The story of a project</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="1" data-find="planteamiento general: polígonos de investigación forense overview: forensic research plots ">
        <summary class="bk-ch-head">
          <span class="bk-num">01</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Overview: forensic research plots" data-es="Planteamiento general: polígonos de investigación forense">Overview: forensic research plots</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 21–39</span><span class="bk-ch-size" data-en="21 pp" data-es="21 págs.">21 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Planteamiento general: polígonos de investigación forense" data-es="Overview: forensic research plots">Planteamiento general: polígonos de investigación forense</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-01-poligonos-de-investigacion-forense.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-01-poligonos-de-investigacion-forense.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="&#x27;Planteamiento general: polígonos de investigación forense&#x27; [Overview: forensic research plots] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 21–39." data-es="&#x27;Planteamiento general: polígonos de investigación forense&#x27; (2026), en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 21–39.">'Planteamiento general: polígonos de investigación forense' [Overview: forensic research plots] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 21–39.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v3p2"><span class="bk-part-name" data-en="Reading the subsurface" data-es="Interpretación del subsuelo">Reading the subsurface</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="2" data-find="mapear lo oculto: herramientas geofísicas en la búsqueda forense mapping the hidden: geophysical tools in forensic search ana caccavari garza, martín cárdenas soto, gerardo cifuentes nava, david escobedo zenil, jesús sánchez gonzález, cristóbal cifuentes ramos y david alejandro flores ramírez">
        <summary class="bk-ch-head">
          <span class="bk-num">02</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Mapping the hidden: geophysical tools in forensic search" data-es="Mapear lo oculto: herramientas geofísicas en la búsqueda forense">Mapping the hidden: geophysical tools in forensic search</span><span class="bk-ch-who" data-en="Ana Caccavari Garza, Martín Cárdenas Soto, Gerardo Cifuentes Nava, David Escobedo Zenil, Jesús Sánchez González, Cristóbal Cifuentes Ramos and David Alejandro Flores Ramírez" data-es="Ana Caccavari Garza, Martín Cárdenas Soto, Gerardo Cifuentes Nava, David Escobedo Zenil, Jesús Sánchez González, Cristóbal Cifuentes Ramos y David Alejandro Flores Ramírez">Ana Caccavari Garza, Martín Cárdenas Soto, Gerardo Cifuentes Nava, David Escobedo Zenil, Jesús Sánchez González, Cristóbal Cifuentes Ramos and David Alejandro Flores Ramírez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 45–65</span><span class="bk-ch-size" data-en="23 pp" data-es="23 págs.">23 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Mapear lo oculto: herramientas geofísicas en la búsqueda forense" data-es="Mapping the hidden: geophysical tools in forensic search">Mapear lo oculto: herramientas geofísicas en la búsqueda forense</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-02-mapear-lo-oculto-geofisica.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-02-mapear-lo-oculto-geofisica.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C. and Flores Ramírez, D. A. (2026) &#x27;Mapear lo oculto: herramientas geofísicas en la búsqueda forense&#x27; [Mapping the hidden: geophysical tools in forensic search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 45–65." data-es="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C. y Flores Ramírez, D. A. (2026) &#x27;Mapear lo oculto: herramientas geofísicas en la búsqueda forense&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 45–65.">Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C. and Flores Ramírez, D. A. (2026) 'Mapear lo oculto: herramientas geofísicas en la búsqueda forense' [Mapping the hidden: geophysical tools in forensic search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 45–65.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="3" data-find="rastreando lo invisible: el georradar en la detección de fosas clandestinas tracking the invisible: ground-penetrating radar in the detection of clandestine graves ana cristina rubio hernández, maría candelaria hernández díaz e iván alejandro briseño ramos">
        <summary class="bk-ch-head">
          <span class="bk-num">03</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Tracking the invisible: ground-penetrating radar in the detection of clandestine graves" data-es="Rastreando lo invisible: el georradar en la detección de fosas clandestinas">Tracking the invisible: ground-penetrating radar in the detection of clandestine graves</span><span class="bk-ch-who" data-en="Ana Cristina Rubio Hernández, María Candelaria Hernández Díaz and Iván Alejandro Briseño Ramos" data-es="Ana Cristina Rubio Hernández, María Candelaria Hernández Díaz e Iván Alejandro Briseño Ramos">Ana Cristina Rubio Hernández, María Candelaria Hernández Díaz and Iván Alejandro Briseño Ramos</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 69–101</span><span class="bk-ch-size" data-en="35 pp" data-es="35 págs.">35 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Rastreando lo invisible: el georradar en la detección de fosas clandestinas" data-es="Tracking the invisible: ground-penetrating radar in the detection of clandestine graves">Rastreando lo invisible: el georradar en la detección de fosas clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-03-rastreando-lo-invisible-georradar.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-03-rastreando-lo-invisible-georradar.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Rubio Hernández, A. C., Hernández Díaz, M. C. and Briseño Ramos, I. A. (2026) &#x27;Rastreando lo invisible: el georradar en la detección de fosas clandestinas&#x27; [Tracking the invisible: ground-penetrating radar in the detection of clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 69–101." data-es="Rubio Hernández, A. C., Hernández Díaz, M. C. y Briseño Ramos, I. A. (2026) &#x27;Rastreando lo invisible: el georradar en la detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 69–101.">Rubio Hernández, A. C., Hernández Díaz, M. C. and Briseño Ramos, I. A. (2026) 'Rastreando lo invisible: el georradar en la detección de fosas clandestinas' [Tracking the invisible: ground-penetrating radar in the detection of clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 69–101.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v3p4"><span class="bk-part-name" data-en="From the air and from space" data-es="Mirada aérea y satelital">From the air and from space</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="4" data-find="luz sobre la tierra: tecnología lidar para la búsqueda forense en jalisco light on the earth: lidar technology for forensic search in jalisco josé luis silván cárdenas, miguel moctezuma, josé manuel madrigal gómez y mariela garfias">
        <summary class="bk-ch-head">
          <span class="bk-num">04</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Light on the Earth: LiDAR technology for forensic search in Jalisco" data-es="Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco">Light on the Earth: LiDAR technology for forensic search in Jalisco</span><span class="bk-ch-who" data-en="José Luis Silván Cárdenas, Miguel Moctezuma, José Manuel Madrigal Gómez and Mariela Garfias" data-es="José Luis Silván Cárdenas, Miguel Moctezuma, José Manuel Madrigal Gómez y Mariela Garfias">José Luis Silván Cárdenas, Miguel Moctezuma, José Manuel Madrigal Gómez and Mariela Garfias</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 107–117</span><span class="bk-ch-size" data-en="13 pp" data-es="13 págs.">13 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco" data-es="Light on the Earth: LiDAR technology for forensic search in Jalisco">Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-04-luz-sobre-la-tierra-lidar.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-04-luz-sobre-la-tierra-lidar.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M. and Garfias, M. (2026) &#x27;Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco&#x27; [Light on the Earth: LiDAR technology for forensic search in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 107–117." data-es="Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M. y Garfias, M. (2026) &#x27;Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 107–117.">Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M. and Garfias, M. (2026) 'Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco' [Light on the Earth: LiDAR technology for forensic search in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 107–117.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="5" data-find="interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan interpreting the colours of memory: space science to find those we are missing josé luis silván cárdenas, miguel moctezuma, mariela garfias y josé manuel madrigal gómez">
        <summary class="bk-ch-head">
          <span class="bk-num">05</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Interpreting the colours of memory: space science to find those we are missing" data-es="Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan">Interpreting the colours of memory: space science to find those we are missing</span><span class="bk-ch-who" data-en="José Luis Silván Cárdenas, Miguel Moctezuma, Mariela Garfias and José Manuel Madrigal Gómez" data-es="José Luis Silván Cárdenas, Miguel Moctezuma, Mariela Garfias y José Manuel Madrigal Gómez">José Luis Silván Cárdenas, Miguel Moctezuma, Mariela Garfias and José Manuel Madrigal Gómez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 121–130</span><span class="bk-ch-size" data-en="12 pp" data-es="12 págs.">12 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan" data-es="Interpreting the colours of memory: space science to find those we are missing">Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-05-colores-de-la-memoria-ciencia-espacial.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-05-colores-de-la-memoria-ciencia-espacial.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L., Moctezuma, M., Garfias, M. and Madrigal Gómez, J. M. (2026) &#x27;Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan&#x27; [Interpreting the colours of memory: space science to find those we are missing], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 121–130." data-es="Silván Cárdenas, J. L., Moctezuma, M., Garfias, M. y Madrigal Gómez, J. M. (2026) &#x27;Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 121–130.">Silván Cárdenas, J. L., Moctezuma, M., Garfias, M. and Madrigal Gómez, J. M. (2026) 'Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan' [Interpreting the colours of memory: space science to find those we are missing], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 121–130.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="6" data-find="instrumentos compactos de percepción remota para la detección de firmas espectrales de interés compact remote-sensing instruments for detecting spectral signatures of interest julio césar rolón garrido">
        <summary class="bk-ch-head">
          <span class="bk-num">06</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Compact remote-sensing instruments for detecting spectral signatures of interest" data-es="Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés">Compact remote-sensing instruments for detecting spectral signatures of interest</span><span class="bk-ch-who" data-en="Julio César Rolón Garrido" data-es="Julio César Rolón Garrido">Julio César Rolón Garrido</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 135–146</span><span class="bk-ch-size" data-en="14 pp" data-es="14 págs.">14 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés" data-es="Compact remote-sensing instruments for detecting spectral signatures of interest">Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-06-instrumentos-compactos-percepcion-remota.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-06-instrumentos-compactos-percepcion-remota.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Rolón Garrido, J. C. (2026) &#x27;Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés&#x27; [Compact remote-sensing instruments for detecting spectral signatures of interest], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 135–146." data-es="Rolón Garrido, J. C. (2026) &#x27;Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 135–146.">Rolón Garrido, J. C. (2026) 'Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés' [Compact remote-sensing instruments for detecting spectral signatures of interest], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 135–146.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="7" data-find="cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense when colours speak: analysing multispectral indices through forensic experimentation virginia estefanía villanueva castorena, andrea ponce chávez y josé luis silván cárdenas">
        <summary class="bk-ch-head">
          <span class="bk-num">07</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="When colours speak: analysing multispectral indices through forensic experimentation" data-es="Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense">When colours speak: analysing multispectral indices through forensic experimentation</span><span class="bk-ch-who" data-en="Virginia Estefanía Villanueva Castorena, Andrea Ponce Chávez and José Luis Silván Cárdenas" data-es="Virginia Estefanía Villanueva Castorena, Andrea Ponce Chávez y José Luis Silván Cárdenas">Virginia Estefanía Villanueva Castorena, Andrea Ponce Chávez and José Luis Silván Cárdenas</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 151–166</span><span class="bk-ch-size" data-en="18 pp" data-es="18 págs.">18 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense" data-es="When colours speak: analysing multispectral indices through forensic experimentation">Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-07-cuando-los-colores-hablan.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-07-cuando-los-colores-hablan.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Villanueva Castorena, V. E., Ponce Chávez, A. and Silván Cárdenas, J. L. (2026) &#x27;Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense&#x27; [When colours speak: analysing multispectral indices through forensic experimentation], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 151–166." data-es="Villanueva Castorena, V. E., Ponce Chávez, A. y Silván Cárdenas, J. L. (2026) &#x27;Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 151–166.">Villanueva Castorena, V. E., Ponce Chávez, A. and Silván Cárdenas, J. L. (2026) 'Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense' [When colours speak: analysing multispectral indices through forensic experimentation], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 151–166.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="8" data-find="buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en jalisco searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in jalisco andrea ponce chávez, césar iván ibarra orozco, virginia estefanía villanueva castorena y josé luis silván cárdenas">
        <summary class="bk-ch-head">
          <span class="bk-num">08</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco" data-es="Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco">Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco</span><span class="bk-ch-who" data-en="Andrea Ponce Chávez, César Iván Ibarra Orozco, Virginia Estefanía Villanueva Castorena and José Luis Silván Cárdenas" data-es="Andrea Ponce Chávez, César Iván Ibarra Orozco, Virginia Estefanía Villanueva Castorena y José Luis Silván Cárdenas">Andrea Ponce Chávez, César Iván Ibarra Orozco, Virginia Estefanía Villanueva Castorena and José Luis Silván Cárdenas</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 169–183</span><span class="bk-ch-size" data-en="17 pp" data-es="17 págs.">17 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco" data-es="Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco">Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-08-temperatura-superficial-fosas.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-08-temperatura-superficial-fosas.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E. and Silván Cárdenas, J. L. (2026) &#x27;Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco&#x27; [Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 169–183." data-es="Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E. y Silván Cárdenas, J. L. (2026) &#x27;Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 169–183.">Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E. and Silván Cárdenas, J. L. (2026) 'Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco' [Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 169–183.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v3p9"><span class="bk-part-name" data-en="Soils and life" data-es="Suelos y vida">Soils and life</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="9" data-find="el suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en jalisco soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in jalisco geovanna alejandra ojeda robles, tunuari roberto chávez gonzález y luis manuel martínez rivera">
        <summary class="bk-ch-head">
          <span class="bk-num">09</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco" data-es="El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco">Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco</span><span class="bk-ch-who" data-en="Geovanna Alejandra Ojeda Robles, Tunuari Roberto Chávez González and Luis Manuel Martínez Rivera" data-es="Geovanna Alejandra Ojeda Robles, Tunuari Roberto Chávez González y Luis Manuel Martínez Rivera">Geovanna Alejandra Ojeda Robles, Tunuari Roberto Chávez González and Luis Manuel Martínez Rivera</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 189–212</span><span class="bk-ch-size" data-en="26 pp" data-es="26 págs.">26 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco" data-es="Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco">El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-09-suelo-testigo-silencioso.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-09-suelo-testigo-silencioso.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ojeda Robles, G. A., Chávez González, T. R. and Martínez Rivera, L. M. (2026) &#x27;El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco&#x27; [Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 189–212." data-es="Ojeda Robles, G. A., Chávez González, T. R. y Martínez Rivera, L. M. (2026) &#x27;El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 189–212.">Ojeda Robles, G. A., Chávez González, T. R. and Martínez Rivera, L. M. (2026) 'El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco' [Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 189–212.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="10" data-find="la tierra no olvida: el sorprendente poder del suelo como evidencia the earth does not forget: the surprising power of soil as evidence luz adriana vizcaíno rodríguez y tunuari roberto chávez gonzález">
        <summary class="bk-ch-head">
          <span class="bk-num">10</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="The earth does not forget: the surprising power of soil as evidence" data-es="La tierra no olvida: el sorprendente poder del suelo como evidencia">The earth does not forget: the surprising power of soil as evidence</span><span class="bk-ch-who" data-en="Luz Adriana Vizcaíno Rodríguez and Tunuari Roberto Chávez González" data-es="Luz Adriana Vizcaíno Rodríguez y Tunuari Roberto Chávez González">Luz Adriana Vizcaíno Rodríguez and Tunuari Roberto Chávez González</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 217–231</span><span class="bk-ch-size" data-en="17 pp" data-es="17 págs.">17 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="La tierra no olvida: el sorprendente poder del suelo como evidencia" data-es="The earth does not forget: the surprising power of soil as evidence">La tierra no olvida: el sorprendente poder del suelo como evidencia</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-10-la-tierra-no-olvida.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-10-la-tierra-no-olvida.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Vizcaíno Rodríguez, L. A. and Chávez González, T. R. (2026) &#x27;La tierra no olvida: el sorprendente poder del suelo como evidencia&#x27; [The earth does not forget: the surprising power of soil as evidence], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 217–231." data-es="Vizcaíno Rodríguez, L. A. y Chávez González, T. R. (2026) &#x27;La tierra no olvida: el sorprendente poder del suelo como evidencia&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 217–231.">Vizcaíno Rodríguez, L. A. and Chávez González, T. R. (2026) 'La tierra no olvida: el sorprendente poder del suelo como evidencia' [The earth does not forget: the surprising power of soil as evidence], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 217–231.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="11" data-find="más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas beyond the probe rod: soil variability and operational criteria for detecting clandestine burials leslie elizabeth lomelí de la cruz y tunuari roberto chávez gonzález">
        <summary class="bk-ch-head">
          <span class="bk-num">11</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials" data-es="Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas">Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials</span><span class="bk-ch-who" data-en="Leslie Elizabeth Lomelí de la Cruz and Tunuari Roberto Chávez González" data-es="Leslie Elizabeth Lomelí de la Cruz y Tunuari Roberto Chávez González">Leslie Elizabeth Lomelí de la Cruz and Tunuari Roberto Chávez González</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 235–255</span><span class="bk-ch-size" data-en="23 pp" data-es="23 págs.">23 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas" data-es="Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials">Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-11-mas-alla-de-la-varilla.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-11-mas-alla-de-la-varilla.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Lomelí de la Cruz, L. E. and Chávez González, T. R. (2026) &#x27;Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas&#x27; [Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 235–255." data-es="Lomelí de la Cruz, L. E. y Chávez González, T. R. (2026) &#x27;Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 235–255.">Lomelí de la Cruz, L. E. and Chávez González, T. R. (2026) 'Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas' [Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 235–255.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="12" data-find="vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de guadalajara vegetation and clandestine graves: ecological patterns with forensic application in the guadalajara metropolitan area maría l. baca cruz y ramón cuevas guzmán">
        <summary class="bk-ch-head">
          <span class="bk-num">12</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area" data-es="Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara">Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area</span><span class="bk-ch-who" data-en="María L. Baca Cruz and Ramón Cuevas Guzmán" data-es="María L. Baca Cruz y Ramón Cuevas Guzmán">María L. Baca Cruz and Ramón Cuevas Guzmán</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 259–278</span><span class="bk-ch-size" data-en="22 pp" data-es="22 págs.">22 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara" data-es="Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area">Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-12-vegetacion-y-fosas-clandestinas.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-12-vegetacion-y-fosas-clandestinas.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Baca Cruz, M. L. and Cuevas Guzmán, R. (2026) &#x27;Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara&#x27; [Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 259–278." data-es="Baca Cruz, M. L. y Cuevas Guzmán, R. (2026) &#x27;Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 259–278.">Baca Cruz, M. L. and Cuevas Guzmán, R. (2026) 'Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara' [Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 259–278.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="13" data-find="la importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas the importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons jessica b. lópez caro, juan carlos gonzález flores, alma cristina padilla de anda y teresita de jesús bustamante flores">
        <summary class="bk-ch-head">
          <span class="bk-num">13</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons" data-es="La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas">The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons</span><span class="bk-ch-who" data-en="Jessica B. López Caro, Juan Carlos González Flores, Alma Cristina Padilla de Anda and Teresita de Jesús Bustamante Flores" data-es="Jessica B. López Caro, Juan Carlos González Flores, Alma Cristina Padilla de Anda y Teresita de Jesús Bustamante Flores">Jessica B. López Caro, Juan Carlos González Flores, Alma Cristina Padilla de Anda and Teresita de Jesús Bustamante Flores</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 283–300</span><span class="bk-ch-size" data-en="20 pp" data-es="20 págs.">20 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas" data-es="The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons">La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-13-entomologia-forense-sistemas-interdisciplinarios.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-13-entomologia-forense-sistemas-interdisciplinarios.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C. and Bustamante Flores, T. J. (2026) &#x27;La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas&#x27; [The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 283–300." data-es="López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C. y Bustamante Flores, T. J. (2026) &#x27;La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 283–300.">López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C. and Bustamante Flores, T. J. (2026) 'La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas' [The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 283–300.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="14" data-find="testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales witnesses underground: arthropods in the soil column of experimental graves georgina adriana quiróz rocha, miguel vásquez bolaños, maría guadalupe gallo solaegui, jocelyn bernardette rojas ceja, josé fernando noriega ruíz y graciela gudiño cabrera">
        <summary class="bk-ch-head">
          <span class="bk-num">14</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Witnesses underground: arthropods in the soil column of experimental graves" data-es="Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales">Witnesses underground: arthropods in the soil column of experimental graves</span><span class="bk-ch-who" data-en="Georgina Adriana Quiróz Rocha, Miguel Vásquez Bolaños, María Guadalupe Gallo Solaegui, Jocelyn Bernardette Rojas Ceja, José Fernando Noriega Ruíz and Graciela Gudiño Cabrera" data-es="Georgina Adriana Quiróz Rocha, Miguel Vásquez Bolaños, María Guadalupe Gallo Solaegui, Jocelyn Bernardette Rojas Ceja, José Fernando Noriega Ruíz y Graciela Gudiño Cabrera">Georgina Adriana Quiróz Rocha, Miguel Vásquez Bolaños, María Guadalupe Gallo Solaegui, Jocelyn Bernardette Rojas Ceja, José Fernando Noriega Ruíz and Graciela Gudiño Cabrera</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 305–321</span><span class="bk-ch-size" data-en="19 pp" data-es="19 págs.">19 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales" data-es="Witnesses underground: arthropods in the soil column of experimental graves">Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-14-testigos-bajo-tierra-artropodos.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-14-testigos-bajo-tierra-artropodos.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F. and Gudiño Cabrera, G. (2026) &#x27;Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales&#x27; [Witnesses underground: arthropods in the soil column of experimental graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 305–321." data-es="Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F. y Gudiño Cabrera, G. (2026) &#x27;Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 305–321.">Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F. and Gudiño Cabrera, G. (2026) 'Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales' [Witnesses underground: arthropods in the soil column of experimental graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 305–321.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="15" data-find="herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas tools for recognising insects of forensic interest in the search for clandestine burials ana laura quiñones loaiza, josé guadalupe robles estrada y david gonzález estrada">
        <summary class="bk-ch-head">
          <span class="bk-num">15</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Tools for recognising insects of forensic interest in the search for clandestine burials" data-es="Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas">Tools for recognising insects of forensic interest in the search for clandestine burials</span><span class="bk-ch-who" data-en="Ana Laura Quiñones Loaiza, José Guadalupe Robles Estrada and David González Estrada" data-es="Ana Laura Quiñones Loaiza, José Guadalupe Robles Estrada y David González Estrada">Ana Laura Quiñones Loaiza, José Guadalupe Robles Estrada and David González Estrada</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 325–359</span><span class="bk-ch-size" data-en="37 pp" data-es="37 págs.">37 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas" data-es="Tools for recognising insects of forensic interest in the search for clandestine burials">Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-15-reconocimiento-de-insectos-forenses.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-15-reconocimiento-de-insectos-forenses.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Quiñones Loaiza, A. L., Robles Estrada, J. G. and González Estrada, D. (2026) &#x27;Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas&#x27; [Tools for recognising insects of forensic interest in the search for clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 325–359." data-es="Quiñones Loaiza, A. L., Robles Estrada, J. G. y González Estrada, D. (2026) &#x27;Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 325–359.">Quiñones Loaiza, A. L., Robles Estrada, J. G. and González Estrada, D. (2026) 'Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas' [Tools for recognising insects of forensic interest in the search for clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 325–359.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="16" data-find="descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la barranca de huentitán: implicaciones para la búsqueda y recuperación de personas (polígono 5) wild, feral and domestic fauna and pig biomodels in the barranca de huentitán: implications for the search for and recovery of persons (plot 5) ana laura quiñones loaiza, juan pablo esparza carlos, luis ignacio iñiguez dávalos, ana cristina rubio hernández, andrea ponce chávez, josé guadalupe robles estrada, tunuari roberto chávez gonzález y eduardo santana castellón">
        <summary class="bk-ch-head">
          <span class="bk-num">16</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (Plot 5)" data-es="Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)">Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (Plot 5)</span><span class="bk-ch-who" data-en="Ana Laura Quiñones Loaiza, Juan Pablo Esparza Carlos, Luis Ignacio Iñiguez Dávalos, Ana Cristina Rubio Hernández, Andrea Ponce Chávez, José Guadalupe Robles Estrada, Tunuari Roberto Chávez González and Eduardo Santana Castellón" data-es="Ana Laura Quiñones Loaiza, Juan Pablo Esparza Carlos, Luis Ignacio Iñiguez Dávalos, Ana Cristina Rubio Hernández, Andrea Ponce Chávez, José Guadalupe Robles Estrada, Tunuari Roberto Chávez González y Eduardo Santana Castellón">Ana Laura Quiñones Loaiza, Juan Pablo Esparza Carlos, Luis Ignacio Iñiguez Dávalos, Ana Cristina Rubio Hernández, Andrea Ponce Chávez, José Guadalupe Robles Estrada, Tunuari Roberto Chávez González and Eduardo Santana Castellón</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 363–398</span><span class="bk-ch-size" data-en="38 pp" data-es="38 págs.">38 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)" data-es="Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (Plot 5)">Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-16-fauna-biomodelos-huentitan.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-16-fauna-biomodelos-huentitan.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R. and Santana Castellón, E. (2026) &#x27;Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)&#x27; [Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (Plot 5)], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 363–398." data-es="Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R. y Santana Castellón, E. (2026) &#x27;Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 363–398.">Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R. and Santana Castellón, E. (2026) 'Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)' [Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (Plot 5)], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 363–398.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v3p17"><span class="bk-part-name" data-en="Post-mortem transformation" data-es="Transformación post mortem">Post-mortem transformation</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="17" data-find="aportes de la tafonomía experimental a la búsqueda e identificación de personas en jalisco: un estudio comparativo contributions of experimental taphonomy to the search for and identification of persons in jalisco: a comparative study itzel ruvalcaba ramos, sonia citlalli saucedo aguilar y sergio alberto quezada godinez">
        <summary class="bk-ch-head">
          <span class="bk-num">17</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study" data-es="Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo">Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study</span><span class="bk-ch-who" data-en="Itzel Ruvalcaba Ramos, Sonia Citlalli Saucedo Aguilar and Sergio Alberto Quezada Godinez" data-es="Itzel Ruvalcaba Ramos, Sonia Citlalli Saucedo Aguilar y Sergio Alberto Quezada Godinez">Itzel Ruvalcaba Ramos, Sonia Citlalli Saucedo Aguilar and Sergio Alberto Quezada Godinez</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 405–430</span><span class="bk-ch-size" data-en="28 pp" data-es="28 págs.">28 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo" data-es="Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study">Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-17-tafonomia-experimental-estudio-comparativo.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-17-tafonomia-experimental-estudio-comparativo.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span class="" data-en="Cite this chapter (Harvard)" data-es="Cómo citar este capítulo (Harvard)">Cite this chapter (Harvard)</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ruvalcaba Ramos, I., Saucedo Aguilar, S. C. and Quezada Godinez, S. A. (2026) &#x27;Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo&#x27; [Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 405–430." data-es="Ruvalcaba Ramos, I., Saucedo Aguilar, S. C. y Quezada Godinez, S. A. (2026) &#x27;Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 405–430.">Ruvalcaba Ramos, I., Saucedo Aguilar, S. C. and Quezada Godinez, S. A. (2026) 'Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo' [Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo, pp. 405–430.</p>
          </div>
        </div>
      </details>
        <div class="bk-empty" hidden data-en="No chapters match that search." data-es="Ningún capítulo coincide con esa búsqueda.">No chapters match that search.</div>
      </div>
        </div>
      </details>
      <details class="bk-how">
        <summary class="bk-how-title">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21c3-4 6-2 9-6"/><path d="M9 9h6"/><path d="M9 13h4"/><path d="M5 3h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 3V5a2 2 0 0 1 1-2z"/></svg>
          <span data-en="How to cite" data-es="Cómo citar">How to cite</span>
          <svg class="bk-how-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
        </summary>
        <div class="bk-how-grid">
          <div class="bk-how-item">
            <div class="bk-cite-label"><span data-en="The whole volume" data-es="El volumen completo">The whole volume</span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo." data-es="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. y Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo.">Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Guadalajara: Gobierno del Estado de Jalisco; Ciudad de México: CentroGeo.</p>
          </div>
        </div>
      </details>
      </div>
      </div>
    </section>

    <!-- ARTICLES -->
    <section class="pub-section">
      <div class="pub-section-header">
        <h2 class="pub-title" id="title-articles">Articles</h2>
      </div>

<div class="pub-grid">
        <article class="pub-card">
          <div class="pub-card-topline">
            <span class="pub-emoji">📑</span>
            <span class="pub-badge" id="a0-badge">Interview</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://www.ifcc-research.org/_files/ugd/00540a_4f9ed0d5f6444a4badcd1c8cc110dea0.pdf" target="_blank" rel="noopener noreferrer" id="a0-title">
              Interpreting the Earth: Technology, Testimony, and the Search for the Disappeared. Interview with Miguel Moctezuma.
            </a>
          </h3>
          <p class="pub-meta" id="a0-meta">
            Moctezuma, M. and Green, M. (2025) Aesthetics of the Unseen, 1(3). Florence: Istituto Fiorentino di Critica Culturale (IFCC). DOI: 10.17605/OSF.IO/75KV4
          </p>
        </article>

        <article class="pub-card">
          <div class="pub-card-topline">
            <span class="pub-emoji">📑</span>
            <span class="pub-badge" id="a1-badge">Peer-reviewed</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://www.sciencedirect.com/science/article/abs/pii/S2352938525002289" target="_blank" rel="noopener noreferrer" id="a1-title">
              Design of spectral indices for the detection of soil pollutants associated with the disappearance of persons
            </a>
          </h3>
          <p class="pub-meta" id="a1-meta">
            J.L. Silván-Cárdenas, A.J. Alegre-Mondragón, J.M. Madrigal-Gómez, C. Silva-Arias (2025)
          </p>
        </article>

        <article class="pub-card">
          <div class="pub-card-topline">
            <span class="pub-emoji">📑</span>
            <span class="pub-badge" id="a2-badge">Peer-reviewed</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://www.sciencedirect.com/science/article/abs/pii/S0379073824001956" target="_blank" rel="noopener noreferrer" id="a2-title">
              Assessing Geospatial Models to Explain the Occurrence of Clandestine Graves in Mexico
            </a>
          </h3>
          <p class="pub-meta" id="a2-meta">
            J.L. Silván-Cárdenas, A.J. Alegre-Mondragón, C. Silva-Arias (2024)
          </p>
        </article>

        <article class="pub-card">
          <div class="pub-card-topline">
            <span class="pub-emoji">📑</span>
            <span class="pub-badge" id="a3-badge">Book chapter</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://link.springer.com/chapter/10.1007/978-3-031-61440-8_14" target="_blank" rel="noopener noreferrer" id="a3-title">
              Espacio Clandestino: A Nationwide Platform to Support Clandestine Graves Search in Mexico
            </a>
          </h3>
          <p class="pub-meta" id="a3-meta">
            J.L. Silván-Cárdenas, A.J. Alegre-Mondragón (2024)
          </p>
        </article>
      </div>
    </section>

    <!-- BLOGS -->
    <section class="pub-section">
      <div class="pub-section-header">
        <h2 class="pub-title" id="title-blogs">Blogs and Insights</h2>
      </div>

      <div class="pub-grid">
        <article class="pub-card">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-ethics.jpg" alt="A woman wrapped in flowers standing in a field of marigolds" loading="lazy">
          </div>
          <div class="pub-card-topline">
            <span class="pub-emoji">📝</span>
            <span class="pub-badge" id="b0-badge">Blog</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://www.frontiertechhub.org/insights/ethics-for-the-disappeared-in-a-technological-age" target="_blank" rel="noopener noreferrer" id="b0-title">
              An ethics for the disappeared in a technological age
            </a>
          </h3>
          <p class="pub-meta" id="b0-meta">
            Miguel Moctezuma, Daniele Rugo &amp; Brad Evans (2026)
          </p>
        </article>

        <article class="pub-card">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-peace.jpg" alt="Gloved hands holding bone fragments from which a seedling has grown" loading="lazy">
          </div>
          <div class="pub-card-topline">
            <span class="pub-emoji">📝</span>
            <span class="pub-badge" id="b1-badge">Blog</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://www.frontiertechhub.org/insights/technological-responses-to-disappearance" target="_blank" rel="noopener noreferrer" id="b1-title">
              On the Frontier of Finding Peace
            </a>
          </h3>
          <p class="pub-meta" id="b1-meta">
            Mariela Garfias &amp; Frontier Tech Hub (2025)
          </p>
        </article>

        <article class="pub-card">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-uwe.jpg" alt="A drone controller showing a thermal image alongside an aerial view of an experimental site" loading="lazy">
          </div>
          <div class="pub-card-topline">
            <span class="pub-emoji">📝</span>
            <span class="pub-badge" id="b2-badge">News story</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://www.uwe.ac.uk/news/mexico-project" target="_blank" rel="noopener noreferrer" id="b2-title">
              Academic playing role in project to find hidden graves in Mexico using drone technology
            </a>
          </h3>
          <p class="pub-meta" id="b2-meta">
            University of the West of England – Bristol (2025)
          </p>
        </article>

        <article class="pub-card">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-drones.jpg" alt="Painting of a mother holding a baby, flanked by drones against a background of roses" loading="lazy">
          </div>
          <div class="pub-card-topline">
            <span class="pub-emoji">📝</span>
            <span class="pub-badge" id="b3-badge">Blog</span>
          </div>
          <h3 class="pub-item-title">
            <a href="https://www.justsecurity.org/105181/drones-graves-mexicos-disappeared/" target="_blank" rel="noopener noreferrer" id="b3-title">
              Camera-Fitted Drones May Help Locate Graves of Mexico's Disappeared
            </a>
          </h3>
          <p class="pub-meta" id="b3-meta">
            Karina García-Reyes &amp; Miguel Moctezuma (2024)
          </p>
        </article>
      </div>
    </section>

  </div>

  <script>
    (function(){
      const STORAGE_KEY = 'found-lang';
      const LEGACY_KEY  = 'found-lang-pubs';

      const translations = {
        en: {
          'pub-header-pill': 'Research · Publications',
          'pub-header-title': 'Publications',
          'title-book': 'The Books',
          'book-title': 'Interpreting Nature to Locate Those We Are Missing',
          'book-meta': 'CentroGeo &amp; SECIHTI · ISBN: 978-607-59992',
          'book-desc': 'This volume brings together biological, physical, and earth sciences to design and test methods for detecting clandestine graves.',
          'book-desc2': 'Volumes 2 and 3, published in December 2026, follow below.',
          'title-articles': 'Articles',
          'a0-badge': 'Interview',
          'a0-title': 'Interpreting the Earth: Technology, Testimony, and the Search for the Disappeared. Interview with Miguel Moctezuma.',
          'a0-meta': 'Moctezuma, M. and Green, M. (2025) Aesthetics of the Unseen, 1(3). Florence: Istituto Fiorentino di Critica Culturale (IFCC). DOI: 10.17605/OSF.IO/75KV4',
          'a1-badge': 'Peer-reviewed',
          'a2-badge': 'Peer-reviewed',
          'a3-badge': 'Book chapter',
          'a1-title': 'Design of spectral indices for the detection of soil pollutants associated with the disappearance of persons',
          'a1-meta': 'J.L. Silván-Cárdenas, A.J. Alegre-Mondragón, J.M. Madrigal-Gómez, C. Silva-Arias (2025)',
          'a2-title': 'Assessing Geospatial Models to Explain the Occurrence of Clandestine Graves in Mexico',
          'a2-meta': 'J.L. Silván-Cárdenas, A.J. Alegre-Mondragón, C. Silva-Arias (2024)',
          'a3-title': 'Espacio Clandestino: A Nationwide Platform to Support Clandestine Graves Search in Mexico',
          'a3-meta': 'J.L. Silván-Cárdenas, A.J. Alegre-Mondragón (2024)',
          'title-blogs': 'Blogs and Insights',
          'b0-badge': 'Blog',
          'b1-badge': 'Blog',
          'b2-badge': 'News story',
          'b3-badge': 'Blog',
          'b0-title': 'An ethics for the disappeared in a technological age',
          'b0-meta': 'Miguel Moctezuma, Daniele Rugo &amp; Brad Evans (2026)',
          'b1-title': 'On the Frontier of Finding Peace',
          'b1-meta': 'Mariela Garfias &amp; Frontier Tech Hub (2025)',
          'b2-title': 'Academic playing role in project to find hidden graves in Mexico using drone technology',
          'b2-meta': 'University of the West of England – Bristol (2025)',
          'b3-title': 'Camera-Fitted Drones May Help Locate Graves of Mexico\'s Disappeared',
          'b3-meta': 'Karina García-Reyes &amp; Miguel Moctezuma (2024)'
        },
        es: {
          'pub-header-pill': 'Investigación · Publicaciones',
          'pub-header-title': 'Publicaciones',
          'title-book': 'Los libros',
          'book-title': 'Interpretar la naturaleza para encontrar a quienes nos faltan',
          'book-meta': 'CentroGeo y SECIHTI · ISBN: 978-607-59992',
          'book-desc': 'Este volumen reúne ciencias biológicas, físicas y de la Tierra para diseñar y probar métodos de detección de fosas clandestinas.',
          'book-desc2': 'Los volúmenes 2 y 3, publicados en diciembre de 2026, aparecen a continuación.',
          'title-articles': 'Artículos',
          'a0-badge': 'Entrevista',
          'a0-title': 'Interpretar la Tierra: tecnología, testimonio y la búsqueda de las personas desaparecidas. Entrevista con Miguel Moctezuma.',
          'a0-meta': 'Moctezuma, M. y Green, M. (2025) Aesthetics of the Unseen, 1(3). Florencia: Istituto Fiorentino di Critica Culturale (IFCC). DOI: 10.17605/OSF.IO/75KV4',
          'a1-badge': 'Revisado por pares',
          'a2-badge': 'Revisado por pares',
          'a3-badge': 'Capítulo de libro',
          'a1-title': 'Diseño de índices espectrales para detectar contaminantes del suelo asociados con la desaparición de personas',
          'a1-meta': 'J.L. Silván-Cárdenas, A.J. Alegre-Mondragón, J.M. Madrigal-Gómez, C. Silva-Arias (2025)',
          'a2-title': 'Evaluación de modelos geoespaciales para explicar la ocurrencia de fosas clandestinas en México',
          'a2-meta': 'J.L. Silván-Cárdenas, A.J. Alegre-Mondragón, C. Silva-Arias (2024)',
          'a3-title': 'Espacio Clandestino: una plataforma nacional para apoyar la búsqueda de fosas clandestinas en México',
          'a3-meta': 'J.L. Silván-Cárdenas, A.J. Alegre-Mondragón (2024)',
          'title-blogs': 'Blogs y reflexiones',
          'b0-badge': 'Blog',
          'b1-badge': 'Blog',
          'b2-badge': 'Nota informativa',
          'b3-badge': 'Blog',
          'b0-title': 'Ética para las personas desaparecidas en la era tecnológica',
          'b0-meta': 'Miguel Moctezuma, Daniele Rugo &amp; Brad Evans (2026)',
          'b1-title': 'En la frontera de encontrar la paz',
          'b1-meta': 'Mariela Garfias &amp; Frontier Tech Hub (2025)',
          'b2-title': 'Académica participa en proyecto para encontrar fosas ocultas en México mediante tecnología de drones',
          'b2-meta': 'University of the West of England – Bristol (2025)',
          'b3-title': 'Drones con cámara pueden ayudar a localizar fosas de personas desaparecidas en México',
          'b3-meta': 'Karina García-Reyes &amp; Miguel Moctezuma (2024)'
        }
      };

      const ids = [
        'pub-header-pill','pub-header-title',
        'title-book','book-title','book-meta','book-desc','book-desc2',
        'title-articles',
        'a0-badge','a0-title','a0-meta',
        'a1-badge','a2-badge','a3-badge',
        'a1-title','a1-meta','a2-title','a2-meta','a3-title','a3-meta',
        'title-blogs',
        'b0-badge','b1-badge','b2-badge','b3-badge',
        'b0-title','b0-meta','b1-title','b1-meta','b2-title','b2-meta','b3-title','b3-meta'
      ];

      function setLanguage(lang){
        const dict = translations[lang] || translations.en;

        ids.forEach(id=>{
          const el = document.getElementById(id);
          if(el && dict[id] !== undefined){
            el.innerHTML = dict[id];
          }
        });

        // the books and highlights swap their own strings (second script below)
        document.querySelectorAll('.lang-btn').forEach(btn=>{
          btn.classList.toggle('active', btn.dataset.lang === lang);
        });

        document.documentElement.setAttribute(
          'lang',
          lang === 'es' ? 'es' : 'en'
        );

        try{ localStorage.setItem(STORAGE_KEY, lang); }catch(e){}
      }

      document.addEventListener('DOMContentLoaded', function(){
        let saved = 'en';
        try{
          const stored = localStorage.getItem(STORAGE_KEY) || localStorage.getItem(LEGACY_KEY);
          if(stored && ['en','es'].includes(stored)) saved = stored;
        }catch(e){}

        setLanguage(saved);

        document.querySelectorAll('.lang-btn').forEach(btn=>{
          btn.addEventListener('click', function(){
            setLanguage(this.dataset.lang);
          });
        });
      });
    })();
  </script>
{% raw %}
  <script>
  (function(){
    var vols = [].slice.call(document.querySelectorAll('.bk-vol'));
    var scopes = [].slice.call(document.querySelectorAll('.bk-scope'));
    if(!scopes.length) return;
    var lang = 'en';
    var COUNT = {en:'%s of %t shown', es:'%s de %t visibles'};
    var DONE  = {en:'Copied', es:'Copiado'};
    var COVER = {en:'Show the chapter downloads', es:'Mostrar la descarga de capítulos'};

    function setupVol(vol){
      var list = vol.querySelector('.bk-list');
      var search = vol.querySelector('.bk-search');
      var toggle = vol.querySelector('.bk-toggle-all');
      var count = vol.querySelector('.bk-count');
      var empty = vol.querySelector('.bk-empty');
      var wrap = vol.querySelector('.bk-wrap');
      var cover = vol.querySelector('.pub-card-media');
      var total = vol.getAttribute('data-total') || '';
      function chapters(){ return [].slice.call(list.querySelectorAll('.bk-ch')); }
      function visible(){ return chapters().filter(function(e){ return e.style.display !== 'none'; }); }
      function allOpen(){
        var v = visible();
        return v.length > 0 && v.every(function(e){ return e.open; });
      }
      function sync(){
        toggle.textContent = allOpen()
          ? (lang === 'es' ? 'Cerrar todo' : 'Collapse all')
          : (lang === 'es' ? 'Abrir todo'  : 'Expand all');
        count.textContent = COUNT[lang].replace('%s', visible().length).replace('%t', total);
        if(cover) cover.setAttribute('aria-label', COVER[lang]);
      }
      function filter(){
        var q = (search.value || '').trim().toLowerCase();
        var shown = 0;
        chapters().forEach(function(el){
          var hit = !q || el.getAttribute('data-find').indexOf(q) !== -1;
          el.style.display = hit ? '' : 'none';
          if(hit) shown++;
        });
        [].slice.call(list.querySelectorAll('.bk-part')).forEach(function(head){
          var any = false, n = head.nextElementSibling;
          while(n && n.classList.contains('bk-ch')){
            if(n.style.display !== 'none') any = true;
            n = n.nextElementSibling;
          }
          head.style.display = any ? '' : 'none';
        });
        empty.hidden = shown > 0;
        sync();
      }
      vol.addEventListener('toggle', sync, true);
      search.addEventListener('input', filter);
      toggle.addEventListener('click', function(){
        var target = !allOpen();
        visible().forEach(function(e){ e.open = target; });
        sync();
      });
      // the cover opens the same disclosure as the bar
      if(wrap && cover){
        var flip = function(){
          wrap.open = !wrap.open;
          if(wrap.open && wrap.scrollIntoView) wrap.scrollIntoView({behavior:'smooth', block:'start'});
        };
        cover.setAttribute('role','button');
        cover.setAttribute('tabindex','0');
        cover.classList.add('bk-cover-click');
        cover.addEventListener('click', flip);
        cover.addEventListener('keydown', function(ev){
          if(ev.key === 'Enter' || ev.key === ' ' || ev.key === 'Spacebar'){ ev.preventDefault(); flip(); }
        });
      }
      vol.classList.add('bk-js');
      return sync;
    }
    var syncs = vols.map(setupVol);

    function setLang(l){
      lang = (l === 'es') ? 'es' : 'en';
      scopes.forEach(function(sec){
        [].slice.call(sec.querySelectorAll('[data-en],[data-html-en],[data-ph-en]')).forEach(function(el){
          if(el.classList.contains('bk-toggle-all')) return;
          var html = el.getAttribute('data-html-' + lang);
          if(html !== null){ el.innerHTML = html; return; }
          var ph = el.getAttribute('data-ph-' + lang);
          if(ph !== null){ el.placeholder = ph; el.setAttribute('aria-label', ph); return; }
          var txt = el.getAttribute('data-' + lang);
          if(txt !== null) el.textContent = txt;
        });
        [].slice.call(sec.querySelectorAll('[data-lang-block]')).forEach(function(el){
          el.hidden = el.getAttribute('data-lang-block') !== lang;
        });
        sec.classList.toggle('bk-es', lang === 'es');
      });
      vols.forEach(function(v){ v.classList.toggle('bk-es', lang === 'es'); });
      syncs.forEach(function(f){ f(); });
    }

    function copy(text, btn){
      var restore = btn.getAttribute('data-' + lang) || btn.textContent;
      var ok = function(){
        btn.textContent = DONE[lang];
        btn.classList.add('is-done');
        setTimeout(function(){ btn.textContent = restore; btn.classList.remove('is-done'); }, 1600);
      };
      if(navigator.clipboard && navigator.clipboard.writeText){
        navigator.clipboard.writeText(text).then(ok, function(){ legacy(text, ok); });
      } else { legacy(text, ok); }
    }
    function legacy(text, ok){
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly','');
      ta.style.cssText = 'position:absolute;left:-9999px;top:0';
      document.body.appendChild(ta); ta.select();
      try{ document.execCommand('copy'); ok(); }catch(e){}
      document.body.removeChild(ta);
    }
    document.addEventListener('click', function(ev){
      var btn = ev.target.closest ? ev.target.closest('.bk-vol .bk-copy') : null;
      if(!btn) return;
      ev.preventDefault();
      var box = btn.closest('.bk-cite') || btn.closest('.bk-how-item');
      var text = box ? box.querySelector('.bk-cite-text') : null;
      if(text) copy(text.textContent.trim(), btn);
    });
    document.querySelectorAll('.lang-btn').forEach(function(b){
      b.addEventListener('click', function(){ setLang(this.dataset.lang); });
    });
    try{
      var saved = localStorage.getItem('found-lang') || localStorage.getItem('found-lang-pubs');
      if(saved === 'es' || saved === 'en') lang = saved;
    }catch(e){}
    setLang(lang);
  })();
  </script>
{% endraw %}
</body>
</html>
