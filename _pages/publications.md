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
    .bk-stats-group{min-width:0;padding-left:1.2rem;text-indent:-1.2rem;text-wrap:balance}
    .bk-stats-group>.fxb:first-child{display:inline-block;width:1.2rem;text-indent:0}
    .bk-stats-group>.fxb:last-child{margin-left:.55rem}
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
    .bk-cite-tools{display:inline-flex;align-items:center;gap:.5rem;margin-left:auto}
    .bk-styles{display:none;border:1px solid var(--gray-200);border-radius:7px;overflow:hidden;background:var(--white)}
    .bk-js .bk-styles{display:inline-flex}
    .bk-style{background:none;border:0;margin:0;color:var(--primary-green);padding:.28rem .6rem;font-size:.68rem;font-weight:700;
      font-family:inherit;letter-spacing:.04em;cursor:pointer;white-space:nowrap;transition:background var(--transition-base)}
    .bk-style + .bk-style{border-left:1px solid var(--gray-200)}
    .bk-style:hover{background:var(--primary-green-soft)}
    .bk-style[aria-pressed="true"]{background:var(--primary-green);color:#fff}
    .bk-style:focus-visible{outline:2px solid var(--gold-accent);outline-offset:-3px}
    .bk-cite-text[hidden]{display:none}
    @media (max-width:600px),(pointer:coarse){
      .bk-cite-label{flex-wrap:wrap}
      .bk-style,.bk-cite-tools .bk-copy{min-height:40px;padding:.3rem .8rem;font-size:.72rem}
    }
    .bk-cite-text{margin:0;font-size:.78rem;line-height:1.6;color:var(--gray-700);word-break:break-word}
    .bk-empty{padding:2rem 1rem;text-align:center;color:#8a938e;font-size:.88rem}
    .bk-full{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.6rem 1rem;margin-top:1rem;padding:1rem 1.1rem;background:var(--white);border:1px solid var(--gray-200);border-left:4px solid var(--gold,#d4af37);border-radius:12px}
    .bk-full-text{display:flex;flex-direction:column;gap:.15rem}
    .bk-full-title{font-weight:800;color:var(--gray-900);font-size:1rem}
    .bk-full-meta{font-size:.8rem;color:#5f6b66}
    .bk-full .bk-acts{margin-top:0}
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
    #books .bk-coord{margin:-.3rem 0 .6rem;font-size:.8rem;line-height:1.45;color:var(--gray-700)}
    .pub-card-media.bk-cover-flat{aspect-ratio:1/1;width:330px;background:#fff}
    .pub-card-media.bk-cover-flat img,.pub-card-media.bk-cover-photo img{object-fit:contain}
    /* ===== Highlights (inside The Books): Fondebrider's prologue + the vol. 2 introduction, side by side ===== */
    .hl-block{margin:0 0 2.75rem;padding:1.6rem 1.6rem 1.75rem;border-radius:24px;box-shadow:var(--shadow-lg);
      background:radial-gradient(circle at 8% 0%,rgba(107,191,154,.20) 0%,transparent 42%),
        radial-gradient(circle at 96% 100%,rgba(212,175,55,.14) 0%,transparent 40%),
        linear-gradient(135deg,var(--primary-green) 0%,var(--primary-green-dark) 100%)}
    #books h3.hl-title{margin:0 0 1.1rem;padding:0;border:0;color:var(--gold-accent);font-size:.78rem;font-weight:800;
      letter-spacing:.16em;text-transform:uppercase;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
    .hl-duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.25rem;align-items:stretch}
    .hl-card{position:relative;display:flex;flex-direction:column;background:var(--white);border-radius:18px;padding:2.1rem 1.6rem 1.1rem;
      box-shadow:0 10px 28px rgba(5,25,16,.28);overflow:hidden}
    .hl-card::before{content:'\201C';position:absolute;top:-.55rem;left:1.1rem;font-family:Georgia,'Times New Roman',serif;
      font-size:5.5rem;line-height:1;color:rgba(212,175,55,.32);pointer-events:none}
    .hl-card::after{content:'';position:absolute;left:0;right:0;top:0;height:4px;
      background:linear-gradient(90deg,var(--gold-accent) 0%,var(--accent-green) 100%)}
    #books blockquote.hl-quote{position:relative;margin:0 0 1.05rem;padding:0;border:0;font-style:normal;color:var(--primary-green-dark)}
    #books blockquote.hl-quote::before{content:none}
    #books .hl-quote p{margin:0;font-family:Georgia,'Times New Roman',serif;font-size:clamp(1.12rem,1.45vw,1.36rem);line-height:1.45}
    #books p.hl-by{margin:0 0 1rem;display:flex;flex-direction:column;align-items:flex-start;gap:.15rem}
    .hl-name{font-weight:800;color:var(--gray-900);font-size:1rem}
    .archive a.hl-name{text-decoration:none;color:var(--gray-900);border-bottom:2px solid rgba(212,175,55,.6)}
    .archive a.hl-name:hover{color:var(--primary-green)}
    .hl-role{font-size:.82rem;color:#5f6b66;line-height:1.45}
    .hl-foot{margin-top:auto;border-top:1px solid var(--gray-200);padding-top:.9rem}
    .hl-row .bk-acts{margin:0}
    .hl-signers>summary{display:flex;align-items:center;gap:.5rem;cursor:pointer;list-style:none;
      padding:.65rem 0;font-size:.86rem;font-weight:800;color:var(--primary-green)}
    .hl-signers>summary::-webkit-details-marker{display:none}
    .hl-signers>summary::marker{content:""}
    .hl-signers>summary:focus-visible{outline:2px solid var(--secondary-green);outline-offset:2px}
    .hl-signers{margin:-.35rem 0 .6rem}
    .hl-signers>summary{padding:.2rem 0 .5rem;font-weight:400;color:var(--gray-900);font-size:.84rem;align-items:flex-start;line-height:1.45}
    .hl-inst-lead{display:block;margin-bottom:.2rem}
    .hl-inst-by{font-weight:800;color:var(--gray-900);font-size:1rem}
    .hl-inst-list{color:#3d4743}
    .hl-kind{font-weight:800;font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;color:var(--secondary-green);margin-right:.3rem}
    .hl-signers>summary .bk-chev{margin-top:1.1rem;flex:0 0 auto}
    .hl-signers[open] .bk-chev{transform:rotate(180deg)}
    .hl-signers ul{margin:0 0 .6rem;padding:0;list-style:none;display:grid;gap:.45rem;font-size:.8rem;line-height:1.4;animation:bkIn .22s ease}
    .hl-signers li{margin:0;padding-left:.75rem;border-left:2px solid var(--primary-green-soft)}
    .hl-signers li strong{display:block;color:var(--gray-900)}
    .hl-signers li span{color:#5f6b66}
    .hl-meta{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.5rem 1rem;margin-top:.7rem}
    .hl-card .bk-how{margin:0;padding:0;border:0;border-radius:0;box-shadow:none;background:none}
    .hl-card .bk-how[open]{flex:1 0 100%}
    .hl-card .bk-how-title{font-size:.8rem;font-weight:700;color:var(--primary-green);gap:.4rem;justify-content:flex-end}
    .hl-card .bk-how[open] .bk-how-title{justify-content:flex-start}
    .hl-card .bk-how-chev{margin-left:0}
    .hl-card .bk-how-grid{margin-top:.6rem}
    .hl-card .bk-how-title svg{width:15px;height:15px;flex:0 0 15px}
    .hl-card .bk-how-item{background:var(--white)}
    @media (max-width:1024px){
      .pub-card-media.bk-cover-flat{width:min(100%,420px);margin:0 auto}
    }
    @media (max-width:760px){
      .hl-block{padding:1rem .8rem 1.05rem;border-radius:18px;margin-bottom:2rem}
      #books h3.hl-title{margin-bottom:.75rem;padding-left:.2rem}
      .hl-duo{grid-template-columns:1fr;gap:.5rem}
      .hl-card{padding:.85rem .9rem .45rem;border-radius:14px}
      .hl-card::before{font-size:3.4rem;top:-.4rem;left:auto;right:.7rem}
      #books .hl-quote p{font-size:.9rem;line-height:1.38}
      #books blockquote.hl-quote{margin-bottom:.45rem}
      #books p.hl-by{margin-bottom:.5rem;gap:.05rem}
      .hl-name{font-size:.9rem}
      .hl-role{font-size:.72rem;line-height:1.35}
      .hl-signers{margin:-.2rem 0 .45rem}
      .hl-signers>summary{font-size:.7rem;line-height:1.3;padding:.05rem 0 .2rem}
      .hl-inst-lead{display:block;margin:0 0 .1rem}
      .hl-inst-by{font-size:.9rem}
      .hl-kind{font-size:.66rem;margin-right:.2rem}
      .hl-signers>summary .bk-chev{margin-top:.05rem}
      .hl-role{font-size:.68rem;line-height:1.3}
      .hl-foot{padding-top:.45rem}
      .hl-card .bk-acts{flex-wrap:nowrap;gap:.45rem}
      .hl-card .bk-acts .bk-btn{flex:1 1 0;justify-content:center;padding:.48rem .4rem;font-size:.76rem}
      .hl-meta{margin-top:.35rem}
    }
    /* ===== PUBLICATIONS REFRESH (Dec 2026): sections, the volumes shelf, articles and blogs ===== */
    /* section heads: title, one-line lede; a hairline between sections */
    .pub-section{margin-bottom:0;padding-top:2.25rem}
    .pub-section:first-of-type{padding-top:.75rem}
    .pub-section + .pub-section{margin-top:3.5rem;padding-top:3rem;border-top:1px solid var(--gray-200)}
    .pub-section-header{display:block;margin-bottom:1.75rem}
    .pub-section h2.pub-title{margin:0;padding-bottom:.7rem}
    .pub-section p.pub-lede{margin:.9rem 0 0;max-width:none;font-size:1rem;line-height:1.55;color:#55635c}
    /* the volumes: one light sage band, the counterpart of the dark Highlights band */
    .bk-shelf{position:relative;padding:1.6rem 1.6rem 1.75rem;border-radius:24px;border:1px solid rgba(var(--primary-green-rgb),.10);
      background:radial-gradient(circle at 100% 0%,rgba(212,175,55,.10) 0%,transparent 38%),
        linear-gradient(180deg,#e6efe7 0%,#dde9df 100%)}
    #books h3.bk-shelf-title{margin:0 0 1.1rem;padding:0;border:0;color:var(--primary-green);font-size:.78rem;font-weight:800;
      letter-spacing:.16em;text-transform:uppercase;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
    .bk-shelf .bk-vol + .bk-vol{margin-top:1.75rem}
    /* each volume: a coloured spine taken from its cover, and a pill to match */
    #volume-1{--vol:#605d96} #volume-2{--vol:#4f7f4f} #volume-3{--vol:#9a8a2c}
    .bk-shelf .bk-pill{border:0;border-left:7px solid var(--vol);box-shadow:0 10px 28px rgba(15,41,31,.12)}
    .bk-vol .pub-pill{color:var(--vol);border-color:var(--vol);background:#fff}
    .bk-vol .pub-pill::before{background:var(--vol)}
    /* cards: calmer hover, the whole card is the link */
    .pub-card:hover{transform:translateY(-3px)}
    .pub-card:hover .pub-badge{transform:none}
    .pub-card--article .pub-item-title a::after,.pub-card--blog .pub-item-title a::after{content:'';position:absolute;inset:0;z-index:1}
    .pub-card--article .pub-item-title a:focus-visible,.pub-card--blog .pub-item-title a:focus-visible{outline:none}
    .pub-card--article:focus-within,.pub-card--blog:focus-within{outline:2px solid var(--secondary-green);outline-offset:3px}
    .pub-card .pub-meta{margin:0;line-height:1.55}
    .pub-go{margin-top:auto;padding-top:1.1rem;display:inline-flex;align-items:center;gap:.35rem;font-size:.82rem;font-weight:800;
      letter-spacing:.02em;color:var(--primary-green)}
    .pub-go svg{width:15px;height:15px;transition:transform var(--transition-base)}
    .pub-card:hover .pub-go svg{transform:translate(2px,-2px)}
    .pub-card:hover .pub-item-title a{color:var(--primary-green)}
    /* articles: two columns, a coloured edge by type */
    .pub-grid--articles{grid-template-columns:repeat(2,minmax(0,1fr));gap:1.25rem}
    .pub-card--article{--kind:var(--secondary-green);padding:1.5rem 1.6rem 1.35rem;border-left:5px solid var(--kind);border-radius:16px}
    .pub-card--article[data-kind="interview"]{--kind:var(--gold-accent)}
    .pub-card--article[data-kind="chapter"]{--kind:#2f6f73}
    .pub-card--article .pub-badge{color:var(--gray-900);background:#fff;border-color:var(--kind)}
    .pub-card--article .pub-item-title{font-size:1.12rem;line-height:1.38}
    /* blogs: four across on wide screens, the photo on top */
    .pub-grid--blogs{grid-template-columns:repeat(4,minmax(0,1fr));gap:1.25rem}
    .pub-card--blog{padding:1.35rem 1.35rem 1.25rem;border-radius:16px}
    .pub-card--blog .pub-thumb{margin:-1.35rem -1.35rem 1.1rem;height:auto;aspect-ratio:16/10}
    .pub-card--blog .pub-item-title{font-size:1.02rem;line-height:1.38}
    .pub-card--blog .pub-meta{font-size:.84rem}
    /* the theme's bottom padding left a blank band above the footer */
    body:has(.pub-shell){padding-bottom:0!important}
    .pub-shell{margin-bottom:0;padding-bottom:4rem;min-height:0}
    .archive:has(.pub-shell){margin-bottom:0}
    body:has(.pub-shell) .page__footer{margin-top:0}
    @media (max-width:1199px){
      .pub-grid--blogs{grid-template-columns:repeat(2,minmax(0,1fr))}
    }
    @media (max-width:860px){
      .pub-grid--articles{grid-template-columns:minmax(0,1fr)}
    }
    @media (max-width:760px){
      .bk-shelf{padding:1rem .6rem .7rem;border-radius:18px}
      #books h3.bk-shelf-title{margin-bottom:.75rem;padding-left:.35rem}
      .bk-shelf .bk-vol + .bk-vol{margin-top:1rem}
      .bk-shelf .bk-pill{border-left-width:5px}
    }
    @media (max-width:600px){
      .pub-section{padding-top:1.5rem}
      .pub-section:first-of-type{padding-top:.25rem}
      .pub-section + .pub-section{margin-top:2.25rem;padding-top:2rem}
      .pub-section-header{margin-bottom:1.1rem}
      .pub-section p.pub-lede{margin-top:.65rem;font-size:.92rem}
      .pub-shell{padding-bottom:2.5rem}
      .pub-card--article{padding:1.1rem 1.1rem 1rem}
      .pub-card--article .pub-item-title{font-size:1.02rem}
      .pub-go{padding-top:.8rem}
      /* blogs become rows: square photo left, text right, as on the Media page */
      .pub-grid--blogs{grid-template-columns:minmax(0,1fr);gap:.75rem}
      .pub-card--blog{display:grid;grid-template-columns:96px minmax(0,1fr);grid-auto-rows:auto;column-gap:.95rem;
        align-content:start;padding:.8rem}
      .pub-card--blog .pub-thumb{grid-row:1 / span 4;margin:0;aspect-ratio:1;height:auto;border-radius:10px;align-self:start}
      .pub-card--blog .pub-thumb::after{display:none}
      .pub-card--blog .pub-card-topline{margin-bottom:.4rem}
      .pub-card--blog .pub-badge{font-size:.66rem;padding:.22rem .6rem}
      .pub-card--blog .pub-item-title{font-size:.95rem;margin-bottom:.3rem}
      .pub-card--blog .pub-meta{font-size:.78rem}
      .pub-card--blog .pub-go{padding-top:.45rem;font-size:.76rem}
      /* the volume pills stay on one line each */
      .bk-vol .pub-card-topline{flex-wrap:wrap;gap:.45rem}
      .bk-vol .pub-pill,.bk-vol .bk-new{white-space:nowrap;font-size:.66rem;letter-spacing:.06em;padding:.28rem .65rem}
    }
    /* very narrow phones (360px): the Spanish "Abrir en el navegador" button pushed past the card */
    @media (max-width:380px){
      .hl-card .bk-acts .bk-btn{min-width:0;gap:.3rem;padding:.48rem .3rem;font-size:.71rem}
      .hl-card .bk-acts .bk-btn svg{display:none}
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
      <div class="found-header-logo"><a class="found-logo-home" href="/" aria-label="FOUND, home"><img class="found-logo-tile" src="/images/logo_FOUND_leaf.png" alt=""></a></div>
      <div class="found-header-divider"></div>
      <div class="found-header-body">
        <div class="found-header-eyebrow fx">FOUND<span class="fxb">{</span><span id="pub-header-pill">Research · Publications</span><span class="fxb">}</span></div>
        <h1 id="pub-header-title">Publications</h1>
      </div>
    </header>

    <!-- THE BOOKS: highlights, then volumes 3, 2 and 1 -->
    <section class="pub-section bk-scope" id="books">
      <div class="pub-section-header">
        <h2 class="pub-title" id="title-book">The Books</h2>
        <p class="pub-lede" data-en="Interpreting Nature to Locate Those We Are Missing: three volumes, free to read and download." data-es="Interpretar la naturaleza para encontrar a quienes nos faltan: tres volúmenes, descarga gratuita.">Interpreting Nature to Locate Those We Are Missing: three volumes, free to read and download.</p>
      </div>

      <!-- HIGHLIGHTS: Fondebrider's prologue and the introduction to volume 2 -->
      <div class="hl-block" id="highlights">
        <h3 class="hl-title" data-en="Highlights" data-es="Destacados">Highlights</h3>
        <div class="hl-duo">
        <article class="hl-card">
          <blockquote class="hl-quote"><p data-en="“Nature can hold traces. Science can help interpret them. But the responsibility to search, identify and return remains an ethical and political obligation.”" data-es="«La naturaleza puede guardar rastros. La ciencia puede ayudar a interpretarlos. Pero la responsabilidad de buscar, identificar y restituir sigue siendo una obligación ética y política.»">“Nature can hold traces. Science can help interpret them. But the responsibility to search, identify and return remains an ethical and political obligation.”</p></blockquote>
          <p class="hl-by"><span class="hl-head"><span class="hl-kind" data-en="Prologue –" data-es="Prólogo –">Prologue –</span> <a class="hl-name" href="/team/luis-fondebrider/">Luis Fondebrider</a></span><span class="hl-role" data-en="Independent Forensic Anthropology Advisor, co-founder of the Argentine Forensic Anthropology Team (EAAF), nominated for the Nobel Peace Prize in 2020 · FOUND advisor" data-es="Asesor independiente en antropología forense, cofundador del Equipo Argentino de Antropología Forense (EAAF), nominado al Premio Nobel de la Paz en 2020 · asesor de FOUND">Independent Forensic Anthropology Advisor, co-founder of the Argentine Forensic Anthropology Team (EAAF), nominated for the Nobel Peace Prize in 2020 · FOUND advisor</span></p>
          <div class="hl-foot">
          <div class="hl-row">
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/prologo-luis-fondebrider.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/prologo-luis-fondebrider.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          </div>
          <div class="hl-meta">
          <details class="bk-how hl-how">
            <summary class="bk-how-title">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21c3-4 6-2 9-6"/><path d="M9 9h6"/><path d="M9 13h4"/><path d="M5 3h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 3V5a2 2 0 0 1 1-2z"/></svg>
              <span data-en="How to cite" data-es="Cómo citar">How to cite</span>
              <svg class="bk-how-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
            </summary>
            <div class="bk-how-grid">
              <div class="bk-how-item">
                <div class="bk-cite-label"><span data-en="Cite this text" data-es="Cómo citar este texto">Cite this text</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
                <p class="bk-cite-text" data-en="Fondebrider, L. (2026) &#x27;Prólogo&#x27; [Prologue], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 9–13." data-es="Fondebrider, L. (2026) &#x27;Prólogo&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 9–13.">Fondebrider, L. (2026) 'Prólogo' [Prologue], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 9–13.</p>
                <p class="bk-cite-text bk-cite-apa" data-html-en="Fondebrider, L. (2026). Prólogo [Prologue]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 9–13). CentroGeo." data-html-es="Fondebrider, L. (2026). Prólogo. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 9–13). CentroGeo." hidden>Fondebrider, L. (2026). Prólogo [Prologue]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 9–13). CentroGeo.</p>
              </div>
            </div>
          </details>
          </div>
          </div>
        </article>
        <article class="hl-card">
          <blockquote class="hl-quote"><p data-en="“Even in the most adverse settings, nature keeps traces. And as long as there are traces, there remains the possibility of reconstructing what happened and finding answers that ease the pain of uncertainty.”" data-es="«Incluso en los escenarios más adversos, la naturaleza conserva huellas. Y mientras existan huellas, prevalece también la posibilidad de reconstruir trayectorias y encontrar respuestas que mitiguen el dolor de la incertidumbre.»">“Even in the most adverse settings, nature keeps traces. And as long as there are traces, there remains the possibility of reconstructing what happened and finding answers that ease the pain of uncertainty.”</p></blockquote>
          <details class="hl-signers">
            <summary><span class="hl-inst"><span class="hl-inst-lead"><span class="hl-kind" data-en="Introduction –" data-es="Introducción –">Introduction –</span> <span class="hl-inst-by" data-en="By the heads of" data-es="Por titulares de">By the heads of</span></span> <span class="hl-inst-list" data-en="UNAM, Universidad de Guadalajara, British Embassy in Mexico, Colombia's Search Unit (UBPD), Mexico's National Search Commission, Jalisco Search Commission, CentroGeo, University of Oxford, National Polytechnic Institute" data-es="UNAM, Universidad de Guadalajara, Embajada Británica en México, Unidad de Búsqueda de Colombia (UBPD), Comisión Nacional de Búsqueda de México, Comisión de Búsqueda de Jalisco, CentroGeo, Universidad de Oxford, Instituto Politécnico Nacional">UNAM, Universidad de Guadalajara, British Embassy in Mexico, Colombia's Search Unit (UBPD), Mexico's National Search Commission, Jalisco Search Commission, CentroGeo, University of Oxford, National Polytechnic Institute</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></summary>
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
          <div class="hl-foot">
          <div class="hl-row">
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/introduccion.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/introduccion.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          </div>
          <div class="hl-meta">
          <details class="bk-how hl-how">
            <summary class="bk-how-title">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21c3-4 6-2 9-6"/><path d="M9 9h6"/><path d="M9 13h4"/><path d="M5 3h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 3V5a2 2 0 0 1 1-2z"/></svg>
              <span data-en="How to cite" data-es="Cómo citar">How to cite</span>
              <svg class="bk-how-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>
            </summary>
            <div class="bk-how-grid">
              <div class="bk-how-item">
                <div class="bk-cite-label"><span data-en="Cite this text" data-es="Cómo citar este texto">Cite this text</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
                <p class="bk-cite-text" data-en="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. and Reyes Sandoval, A. (2026) &#x27;Introducción&#x27; [Introduction], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 19–25." data-es="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. y Reyes Sandoval, A. (2026) &#x27;Introducción&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 19–25.">Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. and Reyes Sandoval, A. (2026) 'Introducción' [Introduction], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 19–25.</p>
                <p class="bk-cite-text bk-cite-apa" data-html-en="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C., &amp;amp; Reyes Sandoval, A. (2026). Introducción [Introduction]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 19–25). CentroGeo." data-html-es="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. y Reyes Sandoval, A. (2026). Introducción. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 19–25). CentroGeo." hidden>Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C., &amp; Reyes Sandoval, A. (2026). Introducción [Introduction]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 19–25). CentroGeo.</p>
              </div>
            </div>
          </details>
          </div>
          </div>
        </article>
        </div>
      </div>

      <!-- THE VOLUMES: one light band, newest first -->
      <div class="bk-shelf">
      <h3 class="bk-shelf-title" data-en="The volumes" data-es="Los volúmenes">The volumes</h3>

{% comment %}
Citations: every "How to cite" holds two paragraphs, Harvard (p.bk-cite-text, data-en/data-es) and APA 7
(p.bk-cite-text.bk-cite-apa, data-html-en/data-html-es, hidden), plus the Harvard/APA and Copy buttons in its
.bk-cite-label. When adding or correcting a chapter, copy a whole .bk-cite block and change both styles in both
languages. APA: no place, no chapter DOI, book title in em, "In"/"&" in English, "En"/"y" (no comma) in Spanish;
with no named author the title comes first.
{% endcomment %}
      <!-- VOLUME 3 -->
      <div class="bk-vol" id="volume-3" data-total="18">
      <div class="bk-pill">
        <article class="pub-card pub-card-featured bk-pill-book">
          <div class="pub-card-inner">
            <div class="pub-card-text">
              <div class="pub-card-topline">
                <span class="pub-pill" data-en="VOLUME 3" data-es="VOLUMEN 3">VOLUME 3</span>
                <span class="bk-new" data-en="New · December 2026" data-es="Nuevo · diciembre de 2026">New · December 2026</span>
              </div>
              <h3 class="pub-item-title" data-en="Effects of burial on the landscape" data-es="Efectos de la inhumación en el paisaje">Effects of burial on the landscape</h3>
              <p class="bk-series-line" data-en="Interpreting Nature to Locate Those We Are Missing · Volume 3" data-es="Interpretar la naturaleza para encontrar a quienes nos faltan · Volumen 3">Interpreting Nature to Locate Those We Are Missing · Volume 3</p>
              <p class="bk-coord" data-en="Coordinated by Víctor Hugo Ávila Barrientos, José Luis Silván Cárdenas, Miguel Moctezuma, Eduardo Santana Castellón and Tunuari Roberto Chávez González" data-es="Coordinación: Víctor Hugo Ávila Barrientos, José Luis Silván Cárdenas, Miguel Moctezuma, Eduardo Santana Castellón y Tunuari Roberto Chávez González">Coordinated by Víctor Hugo Ávila Barrientos, José Luis Silván Cárdenas, Miguel Moctezuma, Eduardo Santana Castellón and Tunuari Roberto Chávez González</p>
              <p class="pub-meta" data-en="2026 · ISBN: 978-607-59992-9-6" data-es="2026 · ISBN: 978-607-59992-9-6">2026 · ISBN: 978-607-59992-9-6</p>
              <p class="pub-desc" data-en="The third volume asks what changes, and what remains, after a clandestine burial: geophysics, LiDAR, multispectral, hyperspectral and thermal imagery, soil science, botany, entomology and experimental taphonomy across five experimental sites in Jalisco." data-es="El tercer volumen pregunta qué cambia, y qué permanece, después de una inhumación clandestina: geofísica, LiDAR, imágenes multiespectrales, hiperespectrales y térmicas, ciencia del suelo, botánica, entomología y tafonomía experimental en cinco sitios de experimentación en Jalisco.">The third volume asks what changes, and what remains, after a clandestine burial: geophysics, LiDAR, multispectral, hyperspectral and thermal imagery, soil science, botany, entomology and experimental taphonomy across five experimental sites in Jalisco.</p>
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
              <span class="bk-stats-group"><span class="fxb">{</span><span class="bk-stats" data-en="Prologue and 17 chapters · free download" data-es="Prólogo y 17 capítulos · descarga gratuita">Prologue and 17 chapters · free download</span><span class="fxb">}</span></span>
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
      <div class="bk-part" data-part="v3front"><span class="bk-part-name" data-en="Prologue" data-es="Prólogo">Prologue</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch bk-ch-front" data-n="P" data-find="prólogo. la memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan prologue. the memory of nature: understanding how the land is transformed, to find those we are missing graciela gudiño cabrera">
        <summary class="bk-ch-head">
          <span class="bk-num">P</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Prologue. The memory of nature: understanding how the land is transformed, to find those we are missing" data-es="Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan">Prologue. The memory of nature: understanding how the land is transformed, to find those we are missing</span><span class="bk-ch-who" data-en="Graciela Gudiño Cabrera" data-es="Graciela Gudiño Cabrera">Graciela Gudiño Cabrera</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 9–12</span><span class="bk-ch-size" data-en="4 pp" data-es="4 págs.">4 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan" data-es="Prologue. The memory of nature: understanding how the land is transformed, to find those we are missing">Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/prologo-graciela-gudino-cabrera.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/prologo-graciela-gudino-cabrera.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span data-en="Cite this text" data-es="Cómo citar este texto">Cite this text</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Gudiño Cabrera, G. (2026) &#x27;Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan&#x27; [Prologue. The memory of nature: understanding how the land is transformed, to find those we are missing], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 9–12." data-es="Gudiño Cabrera, G. (2026) &#x27;Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 9–12.">Gudiño Cabrera, G. (2026) 'Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan' [Prologue. The memory of nature: understanding how the land is transformed, to find those we are missing], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 9–12.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Gudiño Cabrera, G. (2026). Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan [Prologue. The memory of nature: understanding how the land is transformed, to find those we are missing]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 9–12). CentroGeo." data-html-es="Gudiño Cabrera, G. (2026). Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 9–12). CentroGeo." hidden>Gudiño Cabrera, G. (2026). Prólogo. La memoria de la naturaleza: comprender las transformaciones del territorio para encontrar a quienes nos faltan [Prologue. The memory of nature: understanding how the land is transformed, to find those we are missing]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 9–12). CentroGeo.</p>
          </div>
        </div>
      </details>
      <div class="bk-part" data-part="v3p1"><span class="bk-part-name" data-en="The story of a project" data-es="Historia de un proyecto">The story of a project</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch" data-n="1" data-find="planteamiento general: polígonos de investigación forense overview: the forensic experimental sites ">
        <summary class="bk-ch-head">
          <span class="bk-num">01</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Overview: the forensic experimental sites" data-es="Planteamiento general: polígonos de investigación forense">Overview: the forensic experimental sites</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 21–39</span><span class="bk-ch-size" data-en="21 pp" data-es="21 págs.">21 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Planteamiento general: polígonos de investigación forense" data-es="Overview: the forensic experimental sites">Planteamiento general: polígonos de investigación forense</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-01-poligonos-de-investigacion-forense.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-01-poligonos-de-investigacion-forense.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="&#x27;Planteamiento general: polígonos de investigación forense&#x27; [Overview: the forensic experimental sites] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 21–39." data-es="&#x27;Planteamiento general: polígonos de investigación forense&#x27; (2026), en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 21–39.">'Planteamiento general: polígonos de investigación forense' [Overview: the forensic experimental sites] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 21–39.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Planteamiento general: polígonos de investigación forense [Overview: the forensic experimental sites]. (2026). In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 21–39). CentroGeo." data-html-es="Planteamiento general: polígonos de investigación forense. (2026). En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 21–39). CentroGeo." hidden>Planteamiento general: polígonos de investigación forense [Overview: the forensic experimental sites]. (2026). In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 21–39). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C. and Flores Ramírez, D. A. (2026) &#x27;Mapear lo oculto: herramientas geofísicas en la búsqueda forense&#x27; [Mapping the hidden: geophysical tools in forensic search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 45–65." data-es="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C. y Flores Ramírez, D. A. (2026) &#x27;Mapear lo oculto: herramientas geofísicas en la búsqueda forense&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 45–65.">Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C. and Flores Ramírez, D. A. (2026) 'Mapear lo oculto: herramientas geofísicas en la búsqueda forense' [Mapping the hidden: geophysical tools in forensic search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 45–65.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C., &amp;amp; Flores Ramírez, D. A. (2026). Mapear lo oculto: herramientas geofísicas en la búsqueda forense [Mapping the hidden: geophysical tools in forensic search]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 45–65). CentroGeo." data-html-es="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C. y Flores Ramírez, D. A. (2026). Mapear lo oculto: herramientas geofísicas en la búsqueda forense. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 45–65). CentroGeo." hidden>Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Sánchez González, J., Cifuentes Ramos, C., &amp; Flores Ramírez, D. A. (2026). Mapear lo oculto: herramientas geofísicas en la búsqueda forense [Mapping the hidden: geophysical tools in forensic search]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 45–65). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Rubio Hernández, A. C., Hernández Díaz, M. C. and Briseño Ramos, I. A. (2026) &#x27;Rastreando lo invisible: el georradar en la detección de fosas clandestinas&#x27; [Tracking the invisible: ground-penetrating radar in the detection of clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 69–101." data-es="Rubio Hernández, A. C., Hernández Díaz, M. C. y Briseño Ramos, I. A. (2026) &#x27;Rastreando lo invisible: el georradar en la detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 69–101.">Rubio Hernández, A. C., Hernández Díaz, M. C. and Briseño Ramos, I. A. (2026) 'Rastreando lo invisible: el georradar en la detección de fosas clandestinas' [Tracking the invisible: ground-penetrating radar in the detection of clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 69–101.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Rubio Hernández, A. C., Hernández Díaz, M. C., &amp;amp; Briseño Ramos, I. A. (2026). Rastreando lo invisible: el georradar en la detección de fosas clandestinas [Tracking the invisible: ground-penetrating radar in the detection of clandestine graves]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 69–101). CentroGeo." data-html-es="Rubio Hernández, A. C., Hernández Díaz, M. C. y Briseño Ramos, I. A. (2026). Rastreando lo invisible: el georradar en la detección de fosas clandestinas. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 69–101). CentroGeo." hidden>Rubio Hernández, A. C., Hernández Díaz, M. C., &amp; Briseño Ramos, I. A. (2026). Rastreando lo invisible: el georradar en la detección de fosas clandestinas [Tracking the invisible: ground-penetrating radar in the detection of clandestine graves]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 69–101). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M. and Garfias, M. (2026) &#x27;Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco&#x27; [Light on the Earth: LiDAR technology for forensic search in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 107–117." data-es="Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M. y Garfias, M. (2026) &#x27;Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 107–117.">Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M. and Garfias, M. (2026) 'Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco' [Light on the Earth: LiDAR technology for forensic search in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 107–117.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M., &amp;amp; Garfias, M. (2026). Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco [Light on the Earth: LiDAR technology for forensic search in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 107–117). CentroGeo." data-html-es="Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M. y Garfias, M. (2026). Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 107–117). CentroGeo." hidden>Silván Cárdenas, J. L., Moctezuma, M., Madrigal Gómez, J. M., &amp; Garfias, M. (2026). Luz sobre la Tierra: tecnología LiDAR para la búsqueda forense en Jalisco [Light on the Earth: LiDAR technology for forensic search in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 107–117). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L., Moctezuma, M., Garfias, M. and Madrigal Gómez, J. M. (2026) &#x27;Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan&#x27; [Interpreting the colours of memory: space science to find those we are missing], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 121–130." data-es="Silván Cárdenas, J. L., Moctezuma, M., Garfias, M. y Madrigal Gómez, J. M. (2026) &#x27;Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 121–130.">Silván Cárdenas, J. L., Moctezuma, M., Garfias, M. and Madrigal Gómez, J. M. (2026) 'Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan' [Interpreting the colours of memory: space science to find those we are missing], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 121–130.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Silván Cárdenas, J. L., Moctezuma, M., Garfias, M., &amp;amp; Madrigal Gómez, J. M. (2026). Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan [Interpreting the colours of memory: space science to find those we are missing]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 121–130). CentroGeo." data-html-es="Silván Cárdenas, J. L., Moctezuma, M., Garfias, M. y Madrigal Gómez, J. M. (2026). Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 121–130). CentroGeo." hidden>Silván Cárdenas, J. L., Moctezuma, M., Garfias, M., &amp; Madrigal Gómez, J. M. (2026). Interpretando los colores de la memoria: ciencia espacial para encontrar a quienes nos faltan [Interpreting the colours of memory: space science to find those we are missing]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 121–130). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Rolón Garrido, J. C. (2026) &#x27;Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés&#x27; [Compact remote-sensing instruments for detecting spectral signatures of interest], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 135–146." data-es="Rolón Garrido, J. C. (2026) &#x27;Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 135–146.">Rolón Garrido, J. C. (2026) 'Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés' [Compact remote-sensing instruments for detecting spectral signatures of interest], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 135–146.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Rolón Garrido, J. C. (2026). Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés [Compact remote-sensing instruments for detecting spectral signatures of interest]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 135–146). CentroGeo." data-html-es="Rolón Garrido, J. C. (2026). Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 135–146). CentroGeo." hidden>Rolón Garrido, J. C. (2026). Instrumentos compactos de percepción remota para la detección de firmas espectrales de interés [Compact remote-sensing instruments for detecting spectral signatures of interest]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 135–146). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Villanueva Castorena, V. E., Ponce Chávez, A. and Silván Cárdenas, J. L. (2026) &#x27;Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense&#x27; [When colours speak: analysing multispectral indices through forensic experimentation], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 151–166." data-es="Villanueva Castorena, V. E., Ponce Chávez, A. y Silván Cárdenas, J. L. (2026) &#x27;Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 151–166.">Villanueva Castorena, V. E., Ponce Chávez, A. and Silván Cárdenas, J. L. (2026) 'Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense' [When colours speak: analysing multispectral indices through forensic experimentation], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 151–166.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Villanueva Castorena, V. E., Ponce Chávez, A., &amp;amp; Silván Cárdenas, J. L. (2026). Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense [When colours speak: analysing multispectral indices through forensic experimentation]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 151–166). CentroGeo." data-html-es="Villanueva Castorena, V. E., Ponce Chávez, A. y Silván Cárdenas, J. L. (2026). Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 151–166). CentroGeo." hidden>Villanueva Castorena, V. E., Ponce Chávez, A., &amp; Silván Cárdenas, J. L. (2026). Cuando los colores hablan: análisis de índices multiespectrales desde la experimentación forense [When colours speak: analysing multispectral indices through forensic experimentation]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 151–166). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E. and Silván Cárdenas, J. L. (2026) &#x27;Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco&#x27; [Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 169–183." data-es="Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E. y Silván Cárdenas, J. L. (2026) &#x27;Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 169–183.">Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E. and Silván Cárdenas, J. L. (2026) 'Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco' [Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 169–183.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E., &amp;amp; Silván Cárdenas, J. L. (2026). Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco [Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 169–183). CentroGeo." data-html-es="Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E. y Silván Cárdenas, J. L. (2026). Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 169–183). CentroGeo." hidden>Ponce Chávez, A., Ibarra Orozco, C. I., Villanueva Castorena, V. E., &amp; Silván Cárdenas, J. L. (2026). Buscar con tecnología, encontrar con dignidad: análisis de la temperatura superficial como nueva herramienta en la búsqueda de fosas clandestinas en Jalisco [Searching with technology, finding with dignity: surface temperature analysis as a new tool in the search for clandestine graves in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 169–183). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ojeda Robles, G. A., Chávez González, T. R. and Martínez Rivera, L. M. (2026) &#x27;El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco&#x27; [Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 189–212." data-es="Ojeda Robles, G. A., Chávez González, T. R. y Martínez Rivera, L. M. (2026) &#x27;El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 189–212.">Ojeda Robles, G. A., Chávez González, T. R. and Martínez Rivera, L. M. (2026) 'El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco' [Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 189–212.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ojeda Robles, G. A., Chávez González, T. R., &amp;amp; Martínez Rivera, L. M. (2026). El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco [Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 189–212). CentroGeo." data-html-es="Ojeda Robles, G. A., Chávez González, T. R. y Martínez Rivera, L. M. (2026). El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 189–212). CentroGeo." hidden>Ojeda Robles, G. A., Chávez González, T. R., &amp; Martínez Rivera, L. M. (2026). El suelo como testigo silencioso: análisis edáfico-geoquímico experimental como herramienta complementaria para la búsqueda de fosas clandestinas en Jalisco [Soil as a silent witness: experimental soil and geochemical analysis as a complementary tool in the search for clandestine graves in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 189–212). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Vizcaíno Rodríguez, L. A. and Chávez González, T. R. (2026) &#x27;La tierra no olvida: el sorprendente poder del suelo como evidencia&#x27; [The earth does not forget: the surprising power of soil as evidence], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 217–231." data-es="Vizcaíno Rodríguez, L. A. y Chávez González, T. R. (2026) &#x27;La tierra no olvida: el sorprendente poder del suelo como evidencia&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 217–231.">Vizcaíno Rodríguez, L. A. and Chávez González, T. R. (2026) 'La tierra no olvida: el sorprendente poder del suelo como evidencia' [The earth does not forget: the surprising power of soil as evidence], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 217–231.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Vizcaíno Rodríguez, L. A., &amp;amp; Chávez González, T. R. (2026). La tierra no olvida: el sorprendente poder del suelo como evidencia [The earth does not forget: the surprising power of soil as evidence]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 217–231). CentroGeo." data-html-es="Vizcaíno Rodríguez, L. A. y Chávez González, T. R. (2026). La tierra no olvida: el sorprendente poder del suelo como evidencia. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 217–231). CentroGeo." hidden>Vizcaíno Rodríguez, L. A., &amp; Chávez González, T. R. (2026). La tierra no olvida: el sorprendente poder del suelo como evidencia [The earth does not forget: the surprising power of soil as evidence]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 217–231). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Lomelí de la Cruz, L. E. and Chávez González, T. R. (2026) &#x27;Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas&#x27; [Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 235–255." data-es="Lomelí de la Cruz, L. E. y Chávez González, T. R. (2026) &#x27;Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 235–255.">Lomelí de la Cruz, L. E. and Chávez González, T. R. (2026) 'Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas' [Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 235–255.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Lomelí de la Cruz, L. E., &amp;amp; Chávez González, T. R. (2026). Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas [Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 235–255). CentroGeo." data-html-es="Lomelí de la Cruz, L. E. y Chávez González, T. R. (2026). Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 235–255). CentroGeo." hidden>Lomelí de la Cruz, L. E., &amp; Chávez González, T. R. (2026). Más allá de la varilla: variabilidad del suelo y criterios operativos para la detección de inhumaciones clandestinas [Beyond the probe rod: soil variability and operational criteria for detecting clandestine burials]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 235–255). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Baca Cruz, M. L. and Cuevas Guzmán, R. (2026) &#x27;Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara&#x27; [Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 259–278." data-es="Baca Cruz, M. L. y Cuevas Guzmán, R. (2026) &#x27;Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 259–278.">Baca Cruz, M. L. and Cuevas Guzmán, R. (2026) 'Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara' [Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 259–278.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Baca Cruz, M. L., &amp;amp; Cuevas Guzmán, R. (2026). Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara [Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 259–278). CentroGeo." data-html-es="Baca Cruz, M. L. y Cuevas Guzmán, R. (2026). Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 259–278). CentroGeo." hidden>Baca Cruz, M. L., &amp; Cuevas Guzmán, R. (2026). Vegetación y fosas clandestinas: patrones ecológicos con aplicación forense en el área metropolitana de Guadalajara [Vegetation and clandestine graves: ecological patterns with forensic application in the Guadalajara metropolitan area]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 259–278). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C. and Bustamante Flores, T. J. (2026) &#x27;La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas&#x27; [The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 283–300." data-es="López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C. y Bustamante Flores, T. J. (2026) &#x27;La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 283–300.">López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C. and Bustamante Flores, T. J. (2026) 'La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas' [The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 283–300.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C., &amp;amp; Bustamante Flores, T. J. (2026). La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas [The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 283–300). CentroGeo." data-html-es="López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C. y Bustamante Flores, T. J. (2026). La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 283–300). CentroGeo." hidden>López Caro, J. B., González Flores, J. C., Padilla de Anda, A. C., &amp; Bustamante Flores, T. J. (2026). La importancia de la evidencia científica: entomología forense en sistemas interdisciplinarios para la búsqueda de personas desaparecidas [The importance of scientific evidence: forensic entomology in interdisciplinary systems for the search for disappeared persons]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 283–300). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F. and Gudiño Cabrera, G. (2026) &#x27;Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales&#x27; [Witnesses underground: arthropods in the soil column of experimental graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 305–321." data-es="Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F. y Gudiño Cabrera, G. (2026) &#x27;Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 305–321.">Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F. and Gudiño Cabrera, G. (2026) 'Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales' [Witnesses underground: arthropods in the soil column of experimental graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 305–321.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F., &amp;amp; Gudiño Cabrera, G. (2026). Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales [Witnesses underground: arthropods in the soil column of experimental graves]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 305–321). CentroGeo." data-html-es="Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F. y Gudiño Cabrera, G. (2026). Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 305–321). CentroGeo." hidden>Quiróz Rocha, G. A., Vásquez Bolaños, M., Gallo Solaegui, M. G., Rojas Ceja, J. B., Noriega Ruíz, J. F., &amp; Gudiño Cabrera, G. (2026). Testigos bajo tierra: artrópodos en la columna de suelo de fosas experimentales [Witnesses underground: arthropods in the soil column of experimental graves]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 305–321). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Quiñones Loaiza, A. L., Robles Estrada, J. G. and González Estrada, D. (2026) &#x27;Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas&#x27; [Tools for recognising insects of forensic interest in the search for clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 325–359." data-es="Quiñones Loaiza, A. L., Robles Estrada, J. G. y González Estrada, D. (2026) &#x27;Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 325–359.">Quiñones Loaiza, A. L., Robles Estrada, J. G. and González Estrada, D. (2026) 'Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas' [Tools for recognising insects of forensic interest in the search for clandestine burials], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 325–359.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Quiñones Loaiza, A. L., Robles Estrada, J. G., &amp;amp; González Estrada, D. (2026). Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas [Tools for recognising insects of forensic interest in the search for clandestine burials]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 325–359). CentroGeo." data-html-es="Quiñones Loaiza, A. L., Robles Estrada, J. G. y González Estrada, D. (2026). Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 325–359). CentroGeo." hidden>Quiñones Loaiza, A. L., Robles Estrada, J. G., &amp; González Estrada, D. (2026). Herramientas para el reconocimiento de insectos de interés forense para la búsqueda de inhumaciones clandestinas [Tools for recognising insects of forensic interest in the search for clandestine burials]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 325–359). CentroGeo.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch" data-n="16" data-find="descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la barranca de huentitán: implicaciones para la búsqueda y recuperación de personas (polígono 5) wild, feral and domestic fauna and pig biomodels in the barranca de huentitán: implications for the search for and recovery of persons (experimental site 5) ana laura quiñones loaiza, juan pablo esparza carlos, luis ignacio iñiguez dávalos, ana cristina rubio hernández, andrea ponce chávez, josé guadalupe robles estrada, tunuari roberto chávez gonzález y eduardo santana castellón">
        <summary class="bk-ch-head">
          <span class="bk-num">16</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (experimental site 5)" data-es="Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)">Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (experimental site 5)</span><span class="bk-ch-who" data-en="Ana Laura Quiñones Loaiza, Juan Pablo Esparza Carlos, Luis Ignacio Iñiguez Dávalos, Ana Cristina Rubio Hernández, Andrea Ponce Chávez, José Guadalupe Robles Estrada, Tunuari Roberto Chávez González and Eduardo Santana Castellón" data-es="Ana Laura Quiñones Loaiza, Juan Pablo Esparza Carlos, Luis Ignacio Iñiguez Dávalos, Ana Cristina Rubio Hernández, Andrea Ponce Chávez, José Guadalupe Robles Estrada, Tunuari Roberto Chávez González y Eduardo Santana Castellón">Ana Laura Quiñones Loaiza, Juan Pablo Esparza Carlos, Luis Ignacio Iñiguez Dávalos, Ana Cristina Rubio Hernández, Andrea Ponce Chávez, José Guadalupe Robles Estrada, Tunuari Roberto Chávez González and Eduardo Santana Castellón</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 363–398</span><span class="bk-ch-size" data-en="38 pp" data-es="38 págs.">38 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)" data-es="Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (experimental site 5)">Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol3/cap-16-fauna-biomodelos-huentitan.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/cap-16-fauna-biomodelos-huentitan.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R. and Santana Castellón, E. (2026) &#x27;Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)&#x27; [Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (experimental site 5)], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 363–398." data-es="Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R. y Santana Castellón, E. (2026) &#x27;Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 363–398.">Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R. and Santana Castellón, E. (2026) 'Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5)' [Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (experimental site 5)], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 363–398.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R., &amp;amp; Santana Castellón, E. (2026). Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5) [Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (experimental site 5)]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 363–398). CentroGeo." data-html-es="Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R. y Santana Castellón, E. (2026). Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5). En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 363–398). CentroGeo." hidden>Quiñones Loaiza, A. L., Esparza Carlos, J. P., Iñiguez Dávalos, L. I., Rubio Hernández, A. C., Ponce Chávez, A., Robles Estrada, J. G., Chávez González, T. R., &amp; Santana Castellón, E. (2026). Descripción de la interacción de fauna silvestre, feral y doméstica con biomodelos porcinos en la Barranca de Huentitán: implicaciones para la búsqueda y recuperación de personas (Polígono 5) [Wild, feral and domestic fauna and pig biomodels in the Barranca de Huentitán: implications for the search for and recovery of persons (experimental site 5)]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 363–398). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ruvalcaba Ramos, I., Saucedo Aguilar, S. C. and Quezada Godinez, S. A. (2026) &#x27;Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo&#x27; [Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 405–430." data-es="Ruvalcaba Ramos, I., Saucedo Aguilar, S. C. y Quezada Godinez, S. A. (2026) &#x27;Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 405–430.">Ruvalcaba Ramos, I., Saucedo Aguilar, S. C. and Quezada Godinez, S. A. (2026) 'Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo' [Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo, pp. 405–430.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ruvalcaba Ramos, I., Saucedo Aguilar, S. C., &amp;amp; Quezada Godinez, S. A. (2026). Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo [Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 405–430). CentroGeo." data-html-es="Ruvalcaba Ramos, I., Saucedo Aguilar, S. C. y Quezada Godinez, S. A. (2026). Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt; (pp. 405–430). CentroGeo." hidden>Ruvalcaba Ramos, I., Saucedo Aguilar, S. C., &amp; Quezada Godinez, S. A. (2026). Aportes de la tafonomía experimental a la búsqueda e identificación de personas en Jalisco: un estudio comparativo [Contributions of experimental taphonomy to the search for and identification of persons in Jalisco: a comparative study]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em> (pp. 405–430). CentroGeo.</p>
          </div>
        </div>
      </details>
        <div class="bk-empty" hidden data-en="No chapters match that search." data-es="Ningún capítulo coincide con esa búsqueda.">No chapters match that search.</div>
      </div>
      <div class="bk-full">
        <div class="bk-full-text"><span class="bk-full-title" data-en="The complete book" data-es="El libro completo">The complete book</span><span class="bk-full-meta" data-en="Volume 3 · PDF · 466 pp · 22 MB" data-es="Volumen 3 · PDF · 466 págs. · 22 MB">Volume 3 · PDF · 466 pp · 22 MB</span></div>
        <div class="bk-acts"><a class="bk-btn bk-btn-dl" href="/files/libro-vol3/interpretar-la-naturaleza-vol3-completo.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a><a class="bk-btn bk-btn-ghost" href="/files/libro-vol3/interpretar-la-naturaleza-vol3-completo.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a></div>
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
            <div class="bk-cite-label"><span data-en="The whole volume" data-es="El volumen completo">The whole volume</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo. DOI: 10.5281/zenodo.24732017" data-es="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. y Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo. DOI: 10.5281/zenodo.24732017">Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje. Ciudad de México: CentroGeo. DOI: 10.5281/zenodo.24732017</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E., &amp;amp; Chávez González, T. R. (Eds.). (2026). &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt;. CentroGeo. https://doi.org/10.5281/zenodo.24732017" data-html-es="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. y Chávez González, T. R. (Eds.). (2026). &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje&lt;/em&gt;. CentroGeo. https://doi.org/10.5281/zenodo.24732017" hidden>Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E., &amp; Chávez González, T. R. (Eds.). (2026). <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 3: Efectos de la inhumación en el paisaje</em>. CentroGeo. https://doi.org/10.5281/zenodo.24732017</p>
          </div>
        </div>
      </details>
      </div>
      </div>

      <!-- VOLUME 2 -->
      <div class="bk-vol" id="volume-2" data-total="17">
      <div class="bk-pill">
        <article class="pub-card pub-card-featured bk-pill-book">
          <div class="pub-card-inner">
            <div class="pub-card-text">
              <div class="pub-card-topline">
                <span class="pub-pill" data-en="VOLUME 2" data-es="VOLUMEN 2">VOLUME 2</span>
                <span class="bk-new" data-en="New · December 2026" data-es="Nuevo · diciembre de 2026">New · December 2026</span>
              </div>
              <h3 class="pub-item-title" data-en="Territorial suitability for burial: landscapes before the grave" data-es="Aptitud territorial para inhumación, paisajes de antes de la fosa">Territorial suitability for burial: landscapes before the grave</h3>
              <p class="bk-series-line" data-en="Interpreting Nature to Locate Those We Are Missing · Volume 2" data-es="Interpretar la naturaleza para encontrar a quienes nos faltan · Volumen 2">Interpreting Nature to Locate Those We Are Missing · Volume 2</p>
              <p class="bk-coord" data-en="Coordinated by Víctor Hugo Ávila Barrientos, José Luis Silván Cárdenas, Miguel Moctezuma, Eduardo Santana Castellón and Tunuari Roberto Chávez González" data-es="Coordinación: Víctor Hugo Ávila Barrientos, José Luis Silván Cárdenas, Miguel Moctezuma, Eduardo Santana Castellón y Tunuari Roberto Chávez González">Coordinated by Víctor Hugo Ávila Barrientos, José Luis Silván Cárdenas, Miguel Moctezuma, Eduardo Santana Castellón and Tunuari Roberto Chávez González</p>
              <p class="pub-meta" data-en="2026 · ISBN: 978-607-59992-8-9" data-es="2026 · ISBN: 978-607-59992-8-9">2026 · ISBN: 978-607-59992-8-9</p>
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
              <span class="bk-stats-group"><span class="fxb">{</span><span class="bk-stats" data-en="Prologue, introduction and 15 chapters · free download" data-es="Prólogo, introducción y 15 capítulos · descarga gratuita">Prologue, introduction and 15 chapters · free download</span><span class="fxb">}</span></span>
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
      <div class="bk-part" data-part="v2front"><span class="bk-part-name" data-en="Prologue and introduction" data-es="Prólogo e introducción">Prologue and introduction</span><span class="bk-part-rule"></span></div>
      <details class="bk-ch bk-ch-front" data-n="P" data-find="prólogo prologue luis fondebrider">
        <summary class="bk-ch-head">
          <span class="bk-num">P</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Prologue" data-es="Prólogo">Prologue</span><span class="bk-ch-who" data-en="Luis Fondebrider" data-es="Luis Fondebrider">Luis Fondebrider</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 9–13</span><span class="bk-ch-size" data-en="5 pp" data-es="5 págs.">5 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Prólogo" data-es="Prologue">Prólogo</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/prologo-luis-fondebrider.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/prologo-luis-fondebrider.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span data-en="Cite this text" data-es="Cómo citar este texto">Cite this text</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Fondebrider, L. (2026) &#x27;Prólogo&#x27; [Prologue], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 9–13." data-es="Fondebrider, L. (2026) &#x27;Prólogo&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 9–13.">Fondebrider, L. (2026) 'Prólogo' [Prologue], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 9–13.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Fondebrider, L. (2026). Prólogo [Prologue]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 9–13). CentroGeo." data-html-es="Fondebrider, L. (2026). Prólogo. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 9–13). CentroGeo." hidden>Fondebrider, L. (2026). Prólogo [Prologue]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 9–13). CentroGeo.</p>
          </div>
        </div>
      </details>
      <details class="bk-ch bk-ch-front" data-n="I" data-find="introducción introduction leonardo lomelí vanegas, karla alejandrina planter pérez, susannah goshko, luz janeth forero martínez, martha lidia pérez gumecindo, víctor hugo ávila barrientos, pablo lópez ramírez, ciaran martin y arturo reyes sandoval">
        <summary class="bk-ch-head">
          <span class="bk-num">I</span>
          <span class="bk-ch-main"><span class="bk-ch-title" data-en="Introduction" data-es="Introducción">Introduction</span><span class="bk-ch-who" data-en="Leonardo Lomelí Vanegas, Karla Alejandrina Planter Pérez, Susannah Goshko, Luz Janeth Forero Martínez, Martha Lidia Pérez Gumecindo, Víctor Hugo Ávila Barrientos, Pablo López Ramírez, Ciaran Martin and Arturo Reyes Sandoval" data-es="Leonardo Lomelí Vanegas, Karla Alejandrina Planter Pérez, Susannah Goshko, Luz Janeth Forero Martínez, Martha Lidia Pérez Gumecindo, Víctor Hugo Ávila Barrientos, Pablo López Ramírez, Ciaran Martin y Arturo Reyes Sandoval">Leonardo Lomelí Vanegas, Karla Alejandrina Planter Pérez, Susannah Goshko, Luz Janeth Forero Martínez, Martha Lidia Pérez Gumecindo, Víctor Hugo Ávila Barrientos, Pablo López Ramírez, Ciaran Martin and Arturo Reyes Sandoval</span></span>
          <span class="bk-ch-side"><span class="bk-ch-meta"><span class="bk-ch-pages">pp. 19–25</span><span class="bk-ch-size" data-en="7 pp" data-es="7 págs.">7 pp</span></span><svg class="bk-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg></span>
        </summary>
        <div class="bk-ch-body">
          <p class="bk-alt" data-en="Introducción" data-es="Introduction">Introducción</p>
          <div class="bk-acts">
            <a class="bk-btn bk-btn-dl" href="/files/libro-vol2/introduccion.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a>
            <a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/introduccion.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a>
          </div>
          <div class="bk-cite">
            <div class="bk-cite-label"><span data-en="Cite this text" data-es="Cómo citar este texto">Cite this text</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. and Reyes Sandoval, A. (2026) &#x27;Introducción&#x27; [Introduction], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 19–25." data-es="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. y Reyes Sandoval, A. (2026) &#x27;Introducción&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 19–25.">Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. and Reyes Sandoval, A. (2026) 'Introducción' [Introduction], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 19–25.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C., &amp;amp; Reyes Sandoval, A. (2026). Introducción [Introduction]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 19–25). CentroGeo." data-html-es="Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C. y Reyes Sandoval, A. (2026). Introducción. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 19–25). CentroGeo." hidden>Lomelí Vanegas, L., Planter Pérez, K. A., Goshko, S., Forero Martínez, L. J., Pérez Gumecindo, M. L., Ávila Barrientos, V. H., López Ramírez, P., Martin, C., &amp; Reyes Sandoval, A. (2026). Introducción [Introduction]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 19–25). CentroGeo.</p>
          </div>
        </div>
      </details>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H. and Rivera Martínez, A. A. (2026) &#x27;Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas&#x27; [Where the land revealed the absences: real cases of forensic search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 31–63." data-es="Ávila Barrientos, V. H. y Rivera Martínez, A. A. (2026) &#x27;Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 31–63.">Ávila Barrientos, V. H. and Rivera Martínez, A. A. (2026) 'Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas' [Where the land revealed the absences: real cases of forensic search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 31–63.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ávila Barrientos, V. H., &amp;amp; Rivera Martínez, A. A. (2026). Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas [Where the land revealed the absences: real cases of forensic search for disappeared persons]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 31–63). CentroGeo." data-html-es="Ávila Barrientos, V. H. y Rivera Martínez, A. A. (2026). Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 31–63). CentroGeo." hidden>Ávila Barrientos, V. H., &amp; Rivera Martínez, A. A. (2026). Donde el territorio reveló las ausencias: casos reales de búsqueda forense de personas desaparecidas [Where the land revealed the absences: real cases of forensic search for disappeared persons]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 31–63). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H. (2026) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco&#x27; [Interpreting nature to find those we are missing: how science and public policy come together in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 69–76." data-es="Ávila Barrientos, V. H. (2026) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 69–76.">Ávila Barrientos, V. H. (2026) 'Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco' [Interpreting nature to find those we are missing: how science and public policy come together in Jalisco], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 69–76.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ávila Barrientos, V. H. (2026). Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco [Interpreting nature to find those we are missing: how science and public policy come together in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 69–76). CentroGeo." data-html-es="Ávila Barrientos, V. H. (2026). Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 69–76). CentroGeo." hidden>Ávila Barrientos, V. H. (2026). Interpretar la naturaleza para encontrar a quienes nos faltan: cómo la ciencia y la política pública se unen en Jalisco [Interpreting nature to find those we are missing: how science and public policy come together in Jalisco]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 69–76). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Chávez González, T. R. (2026) &#x27;La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda&#x27; [Physical, biological and human synergy at work to reintegrate life: territorial suitability for search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 81–103." data-es="Chávez González, T. R. (2026) &#x27;La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 81–103.">Chávez González, T. R. (2026) 'La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda' [Physical, biological and human synergy at work to reintegrate life: territorial suitability for search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 81–103.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Chávez González, T. R. (2026). La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda [Physical, biological and human synergy at work to reintegrate life: territorial suitability for search]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 81–103). CentroGeo." data-html-es="Chávez González, T. R. (2026). La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 81–103). CentroGeo." hidden>Chávez González, T. R. (2026). La sinergia física, biológica y humana ocurriendo para reintegrar la vida: aptitud territorial para la búsqueda [Physical, biological and human synergy at work to reintegrate life: territorial suitability for search]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 81–103). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L. (2026) &#x27;Avances en las probabilidades para encontrar fosas clandestinas&#x27; [Advances in the probability of finding clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 107–115." data-es="Silván Cárdenas, J. L. (2026) &#x27;Avances en las probabilidades para encontrar fosas clandestinas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 107–115.">Silván Cárdenas, J. L. (2026) 'Avances en las probabilidades para encontrar fosas clandestinas' [Advances in the probability of finding clandestine graves], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 107–115.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Silván Cárdenas, J. L. (2026). Avances en las probabilidades para encontrar fosas clandestinas [Advances in the probability of finding clandestine graves]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 107–115). CentroGeo." data-html-es="Silván Cárdenas, J. L. (2026). Avances en las probabilidades para encontrar fosas clandestinas. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 107–115). CentroGeo." hidden>Silván Cárdenas, J. L. (2026). Avances en las probabilidades para encontrar fosas clandestinas [Advances in the probability of finding clandestine graves]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 107–115). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Moctezuma, M. and Meza Ponce, M. C. (2026) &#x27;De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda&#x27; [From a local effort to a global project: families’ knowledge at the centre of the search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 119–127." data-es="Moctezuma, M. y Meza Ponce, M. C. (2026) &#x27;De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 119–127.">Moctezuma, M. and Meza Ponce, M. C. (2026) 'De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda' [From a local effort to a global project: families’ knowledge at the centre of the search], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 119–127.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Moctezuma, M., &amp;amp; Meza Ponce, M. C. (2026). De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda [From a local effort to a global project: families’ knowledge at the centre of the search]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 119–127). CentroGeo." data-html-es="Moctezuma, M. y Meza Ponce, M. C. (2026). De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 119–127). CentroGeo." hidden>Moctezuma, M., &amp; Meza Ponce, M. C. (2026). De un esfuerzo local a un proyecto global: el saber de las familias en el centro de la búsqueda [From a local effort to a global project: families’ knowledge at the centre of the search]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 119–127). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Santana Castellón, E. (2026) &#x27;Los museos universitarios y la búsqueda de personas desaparecidas&#x27; [University museums and the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 131–144." data-es="Santana Castellón, E. (2026) &#x27;Los museos universitarios y la búsqueda de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 131–144.">Santana Castellón, E. (2026) 'Los museos universitarios y la búsqueda de personas desaparecidas' [University museums and the search for disappeared persons], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 131–144.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Santana Castellón, E. (2026). Los museos universitarios y la búsqueda de personas desaparecidas [University museums and the search for disappeared persons]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 131–144). CentroGeo." data-html-es="Santana Castellón, E. (2026). Los museos universitarios y la búsqueda de personas desaparecidas. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 131–144). CentroGeo." hidden>Santana Castellón, E. (2026). Los museos universitarios y la búsqueda de personas desaparecidas [University museums and the search for disappeared persons]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 131–144). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Rubio Pérez, T. G., Chávez González, T. R. and Campos Cornejo, D. R. (2026) &#x27;Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27; [Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 153–178." data-es="Rubio Pérez, T. G., Chávez González, T. R. y Campos Cornejo, D. R. (2026) &#x27;Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 153–178.">Rubio Pérez, T. G., Chávez González, T. R. and Campos Cornejo, D. R. (2026) 'Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara' [Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 153–178.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Rubio Pérez, T. G., Chávez González, T. R., &amp;amp; Campos Cornejo, D. R. (2026). Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara [Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 153–178). CentroGeo." data-html-es="Rubio Pérez, T. G., Chávez González, T. R. y Campos Cornejo, D. R. (2026). Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 153–178). CentroGeo." hidden>Rubio Pérez, T. G., Chávez González, T. R., &amp; Campos Cornejo, D. R. (2026). Paisaje antropogénico: una lectura territorial y urbana de los sitios de inhumación clandestina en el área metropolitana de Guadalajara [Anthropogenic landscape: a territorial and urban reading of clandestine burial sites in the Guadalajara metropolitan area]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 153–178). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R. and Jardel Peláez, E. J. (2026) &#x27;Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27; [Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 183–206." data-es="Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R. y Jardel Peláez, E. J. (2026) &#x27;Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 183–206.">Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R. and Jardel Peláez, E. J. (2026) 'Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara' [Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 183–206.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R., &amp;amp; Jardel Peláez, E. J. (2026). Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara [Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 183–206). CentroGeo." data-html-es="Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R. y Jardel Peláez, E. J. (2026). Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 183–206). CentroGeo." hidden>Rubio Pérez, T. G., Márquez Martínez, P. J., Chávez González, T. R., &amp; Jardel Peláez, E. J. (2026). Paisaje geogénico: geomorfoedafología y búsqueda de sitios de inhumación clandestina en el área metropolitana de Guadalajara [Geogenic landscape: geomorphology, soils and the search for clandestine burial sites in the Guadalajara metropolitan area]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 183–206). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L. and Alegre Mondragón, A. J. (2026) &#x27;Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México&#x27; [Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 211–228." data-es="Silván Cárdenas, J. L. y Alegre Mondragón, A. J. (2026) &#x27;Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 211–228.">Silván Cárdenas, J. L. and Alegre Mondragón, A. J. (2026) 'Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México' [Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 211–228.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Silván Cárdenas, J. L., &amp;amp; Alegre Mondragón, A. J. (2026). Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México [Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 211–228). CentroGeo." data-html-es="Silván Cárdenas, J. L. y Alegre Mondragón, A. J. (2026). Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 211–228). CentroGeo." hidden>Silván Cárdenas, J. L., &amp; Alegre Mondragón, A. J. (2026). Espacio Clandestino: ciencia geoespacial al servicio de la búsqueda de personas en México [Espacio Clandestino: geospatial science in the service of the search for disappeared persons in Mexico]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 211–228). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Garfias, M. and Gil Meza, M. (2026) &#x27;El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México&#x27; [The other face of disappearance: women, searching and indirect victimisation in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 235–245." data-es="Garfias, M. y Gil Meza, M. (2026) &#x27;El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 235–245.">Garfias, M. and Gil Meza, M. (2026) 'El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México' [The other face of disappearance: women, searching and indirect victimisation in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 235–245.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Garfias, M., &amp;amp; Gil Meza, M. (2026). El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México [The other face of disappearance: women, searching and indirect victimisation in Mexico]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 235–245). CentroGeo." data-html-es="Garfias, M. y Gil Meza, M. (2026). El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 235–245). CentroGeo." hidden>Garfias, M., &amp; Gil Meza, M. (2026). El otro rostro de la desaparición: mujeres, búsqueda y victimización indirecta en México [The other face of disappearance: women, searching and indirect victimisation in Mexico]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 235–245). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ruvalcaba Gómez, C. (2026) &#x27;La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública&#x27; [Science in the face of absence: the socio-political task of the public university], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 249–261." data-es="Ruvalcaba Gómez, C. (2026) &#x27;La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 249–261.">Ruvalcaba Gómez, C. (2026) 'La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública' [Science in the face of absence: the socio-political task of the public university], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 249–261.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ruvalcaba Gómez, C. (2026). La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública [Science in the face of absence: the socio-political task of the public university]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 249–261). CentroGeo." data-html-es="Ruvalcaba Gómez, C. (2026). La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 249–261). CentroGeo." hidden>Ruvalcaba Gómez, C. (2026). La ciencia frente a la ausencia: la tarea sociopolítica de la universidad pública [Science in the face of absence: the socio-political task of the public university]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 249–261). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Cartagena López, A. M. (2026) &#x27;Cuerpos desechables: la política de la desaparición&#x27; [Disposable bodies: the politics of disappearance], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 265–275." data-es="Cartagena López, A. M. (2026) &#x27;Cuerpos desechables: la política de la desaparición&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 265–275.">Cartagena López, A. M. (2026) 'Cuerpos desechables: la política de la desaparición' [Disposable bodies: the politics of disappearance], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 265–275.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Cartagena López, A. M. (2026). Cuerpos desechables: la política de la desaparición [Disposable bodies: the politics of disappearance]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 265–275). CentroGeo." data-html-es="Cartagena López, A. M. (2026). Cuerpos desechables: la política de la desaparición. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 265–275). CentroGeo." hidden>Cartagena López, A. M. (2026). Cuerpos desechables: la política de la desaparición [Disposable bodies: the politics of disappearance]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 265–275). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L. and Chávez González, T. R. (2026) &#x27;Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales&#x27; [Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 279–299." data-es="Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L. y Chávez González, T. R. (2026) &#x27;Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 279–299.">Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L. and Chávez González, T. R. (2026) 'Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales' [Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 279–299.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L., &amp;amp; Chávez González, T. R. (2026). Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales [Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 279–299). CentroGeo." data-html-es="Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L. y Chávez González, T. R. (2026). Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 279–299). CentroGeo." hidden>Santana Castellón, E., Silván Cárdenas, J. L., Moctezuma, M., Caccavari Garza, A. L., &amp; Chávez González, T. R. (2026). Las universidades públicas ante la crisis de personas desaparecidas: recomendaciones para programas académicos integrales [Public universities and the crisis of disappeared persons: recommendations for comprehensive academic programmes]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 279–299). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Luis Navarro, K. F., Mora Mora, E. M. and Chávez González, T. R. (2026) &#x27;La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México&#x27; [The pressing need for professionalisation and science in the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 303–323." data-es="Luis Navarro, K. F., Mora Mora, E. M. y Chávez González, T. R. (2026) &#x27;La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México&#x27;, en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 303–323.">Luis Navarro, K. F., Mora Mora, E. M. and Chávez González, T. R. (2026) 'La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México' [The pressing need for professionalisation and science in the search for disappeared persons in Mexico], in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 303–323.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Luis Navarro, K. F., Mora Mora, E. M., &amp;amp; Chávez González, T. R. (2026). La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México [The pressing need for professionalisation and science in the search for disappeared persons in Mexico]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 303–323). CentroGeo." data-html-es="Luis Navarro, K. F., Mora Mora, E. M. y Chávez González, T. R. (2026). La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México. En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 303–323). CentroGeo." hidden>Luis Navarro, K. F., Mora Mora, E. M., &amp; Chávez González, T. R. (2026). La imperante necesidad de profesionalización y la ciencia en la búsqueda de personas desaparecidas en México [The pressing need for professionalisation and science in the search for disappeared persons in Mexico]. In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 303–323). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="&#x27;Buscar hasta encontrar: voces desde los espacios de experimentación forense&#x27; [Searching until we find: voices from the forensic experimentation sites] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 327–342." data-es="&#x27;Buscar hasta encontrar: voces desde los espacios de experimentación forense&#x27; (2026), en V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 327–342.">'Buscar hasta encontrar: voces desde los espacios de experimentación forense' [Searching until we find: voices from the forensic experimentation sites] (2026), in V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón and T. R. Chávez González (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo, pp. 327–342.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Buscar hasta encontrar: voces desde los espacios de experimentación forense [Searching until we find: voices from the forensic experimentation sites]. (2026). In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp;amp; T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 327–342). CentroGeo." data-html-es="Buscar hasta encontrar: voces desde los espacios de experimentación forense. (2026). En V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón y T. R. Chávez González (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt; (pp. 327–342). CentroGeo." hidden>Buscar hasta encontrar: voces desde los espacios de experimentación forense [Searching until we find: voices from the forensic experimentation sites]. (2026). In V. H. Ávila Barrientos, J. L. Silván Cárdenas, M. Moctezuma, E. Santana Castellón, &amp; T. R. Chávez González (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em> (pp. 327–342). CentroGeo.</p>
          </div>
        </div>
      </details>
        <div class="bk-empty" hidden data-en="No chapters match that search." data-es="Ningún capítulo coincide con esa búsqueda.">No chapters match that search.</div>
      </div>
      <div class="bk-full">
        <div class="bk-full-text"><span class="bk-full-title" data-en="The complete book" data-es="El libro completo">The complete book</span><span class="bk-full-meta" data-en="Volume 2 · PDF · 362 pp · 16 MB" data-es="Volumen 2 · PDF · 362 págs. · 16 MB">Volume 2 · PDF · 362 pp · 16 MB</span></div>
        <div class="bk-acts"><a class="bk-btn bk-btn-dl" href="/files/libro-vol2/interpretar-la-naturaleza-vol2-completo.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a><a class="bk-btn bk-btn-ghost" href="/files/libro-vol2/interpretar-la-naturaleza-vol2-completo.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a></div>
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
            <div class="bk-cite-label"><span data-en="The whole volume" data-es="El volumen completo">The whole volume</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo. DOI: 10.5281/zenodo.24731309" data-es="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. y Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo. DOI: 10.5281/zenodo.24731309">Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. and Chávez González, T. R. (eds.) (2026) Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa. Ciudad de México: CentroGeo. DOI: 10.5281/zenodo.24731309</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E., &amp;amp; Chávez González, T. R. (Eds.). (2026). &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt;. CentroGeo. https://doi.org/10.5281/zenodo.24731309" data-html-es="Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E. y Chávez González, T. R. (Eds.). (2026). &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa&lt;/em&gt;. CentroGeo. https://doi.org/10.5281/zenodo.24731309" hidden>Ávila Barrientos, V. H., Silván Cárdenas, J. L., Moctezuma, M., Santana Castellón, E., &amp; Chávez González, T. R. (Eds.). (2026). <em>Interpretar la naturaleza para encontrar a quienes nos faltan, vol. 2: Aptitud territorial para inhumación, paisajes de antes de la fosa</em>. CentroGeo. https://doi.org/10.5281/zenodo.24731309</p>
          </div>
        </div>
      </details>
      </div>
      </div>

      <!-- VOLUME 1 -->
      <div class="bk-vol" id="volume-1" data-total="17">
      <div class="bk-pill">
        <article class="pub-card pub-card-featured bk-pill-book">
          <div class="pub-card-inner">
            <div class="pub-card-text">
              <div class="pub-card-topline">
                <span class="pub-pill" data-en="VOLUME 1" data-es="VOLUMEN 1">VOLUME 1</span>
              </div>

              <h3 class="pub-item-title" id="book-title">
                Biological, physical and earth sciences applied to the detection of clandestine burials
              </h3>
              <p class="bk-series-line" id="book-series">Interpreting Nature to Locate Those We Are Missing · Volume 1</p>
              <p class="bk-coord" data-en="Coordinated by Víctor Hugo Ávila Barrientos, Tunuari Roberto Chávez González and José Luis Silván Cárdenas" data-es="Coordinación: Víctor Hugo Ávila Barrientos, Tunuari Roberto Chávez González y José Luis Silván Cárdenas">Coordinated by Víctor Hugo Ávila Barrientos, Tunuari Roberto Chávez González and José Luis Silván Cárdenas</p>

              <p class="pub-meta" id="book-meta">
                2024 · ISBN: 978-607-59992-1-0
              </p>

              <p class="pub-desc" id="book-desc">
                This volume brings together biological, physical, and earth sciences to design and test methods for detecting clandestine graves.
              </p>

            </div>

            <div class="pub-card-media bk-cover-flat">
              <img src="/images/libro-vol1-cover-web.jpg" alt="Cover of volume 1: Ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas" width="1000" height="993" loading="lazy">
            </div>
          </div>
        </article>

      <!-- chapters, collapsed until the bar or the cover is clicked -->
      <details class="bk-wrap">
        <summary class="bk-bar">
          <span class="bk-bar-main">
            <span class="bk-bar-title" data-en="Chapter downloads" data-es="Descarga de capítulos">Chapter downloads</span>
            <span class="bk-bar-meta">
              <span class="bk-stats-group"><span class="fxb">{</span><span class="bk-stats" data-en="17 chapters · free download" data-es="17 capítulos · descarga gratuita">17 chapters · free download</span><span class="fxb">}</span></span>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Moctezuma Barraza, M. and García Reyes, K. G. (2024) &#x27;Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco&#x27; [Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 63–106." data-es="Moctezuma Barraza, M. y García Reyes, K. G. (2024) &#x27;Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 63–106.">Moctezuma Barraza, M. and García Reyes, K. G. (2024) 'Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco' [Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 63–106.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Moctezuma Barraza, M., &amp;amp; García Reyes, K. G. (2024). Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco [Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 63–106). CentroGeo." data-html-es="Moctezuma Barraza, M. y García Reyes, K. G. (2024). Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 63–106). CentroGeo." hidden>Moctezuma Barraza, M., &amp; García Reyes, K. G. (2024). Interpretando señales en la naturaleza: los saberes de mujeres buscadoras influenciando las prácticas de búsqueda en Jalisco [Interpreting signals in nature: buscadoras’ knowledge shaping search practices in Jalisco]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 63–106). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) &#x27;Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras&#x27; [Knowledge born of pain: testimonies and proposals of the searching mothers], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 107–132." data-es="Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A. y González Ruiz, G. A. (2024) &#x27;Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 107–132.">Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) 'Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras' [Knowledge born of pain: testimonies and proposals of the searching mothers], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 107–132.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A., &amp;amp; González Ruiz, G. A. (2024). Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras [Knowledge born of pain: testimonies and proposals of the searching mothers]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 107–132). CentroGeo." data-html-es="Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A. y González Ruiz, G. A. (2024). Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 107–132). CentroGeo." hidden>Pereira Benítez, J. D., Santana Castellón, E., Chávez González, T. R., Linton Padilla, L. A., &amp; González Ruiz, G. A. (2024). Saberes nacidos del dolor: testimonios y propuestas de las madres buscadoras [Knowledge born of pain: testimonies and proposals of the searching mothers]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 107–132). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Santana, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) &#x27;Las madres buscadoras hacen ciencia ciudadana&#x27; [Searching mothers (madres buscadoras) do citizen science], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 133–172." data-es="Santana, E., Chávez González, T. R., Linton Padilla, L. A. y González Ruiz, G. A. (2024) &#x27;Las madres buscadoras hacen ciencia ciudadana&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 133–172.">Santana, E., Chávez González, T. R., Linton Padilla, L. A. and González Ruiz, G. A. (2024) 'Las madres buscadoras hacen ciencia ciudadana' [Searching mothers (madres buscadoras) do citizen science], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 133–172.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Santana, E., Chávez González, T. R., Linton Padilla, L. A., &amp;amp; González Ruiz, G. A. (2024). Las madres buscadoras hacen ciencia ciudadana [Searching mothers (madres buscadoras) do citizen science]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 133–172). CentroGeo." data-html-es="Santana, E., Chávez González, T. R., Linton Padilla, L. A. y González Ruiz, G. A. (2024). Las madres buscadoras hacen ciencia ciudadana. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 133–172). CentroGeo." hidden>Santana, E., Chávez González, T. R., Linton Padilla, L. A., &amp; González Ruiz, G. A. (2024). Las madres buscadoras hacen ciencia ciudadana [Searching mothers (madres buscadoras) do citizen science]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 133–172). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ) (2024) &#x27;Experimentación forense: la historia de un proyecto&#x27; [Forensic experimentation: the story of a project], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 173–196." data-es="Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ) (2024) &#x27;Experimentación forense: la historia de un proyecto&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 173–196.">Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ) (2024) 'Experimentación forense: la historia de un proyecto' [Forensic experimentation: the story of a project], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 173–196.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ). (2024). Experimentación forense: la historia de un proyecto [Forensic experimentation: the story of a project]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 173–196). CentroGeo." data-html-es="Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ). (2024). Experimentación forense: la historia de un proyecto. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 173–196). CentroGeo." hidden>Comisión de Búsqueda de Personas del Estado de Jalisco (COBUPEJ). (2024). Experimentación forense: la historia de un proyecto [Forensic experimentation: the story of a project]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 173–196). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Pereira Benítez, J. D. and Vizcaíno Rodríguez, L. A. (2024) &#x27;Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas&#x27; [Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 197–228." data-es="Pereira Benítez, J. D. y Vizcaíno Rodríguez, L. A. (2024) &#x27;Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 197–228.">Pereira Benítez, J. D. and Vizcaíno Rodríguez, L. A. (2024) 'Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas' [Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 197–228.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Pereira Benítez, J. D., &amp;amp; Vizcaíno Rodríguez, L. A. (2024). Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas [Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 197–228). CentroGeo." data-html-es="Pereira Benítez, J. D. y Vizcaíno Rodríguez, L. A. (2024). Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 197–228). CentroGeo." hidden>Pereira Benítez, J. D., &amp; Vizcaíno Rodríguez, L. A. (2024). Sentir el viento y mirar al cielo para encontrarte en tierra: la lectura de condiciones climato-meteorológicas y de otros aspectos naturales como herramienta para la búsqueda en campo y la identificación de personas desaparecidas [Feeling the wind and looking at the sky to find you on the ground: reading climatic-meteorological conditions and other natural features as a tool for field search and the identification of disappeared persons]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 197–228). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A. and Sánchez González, J. (2024) &#x27;Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución&#x27; [Experimental forensic observation using high-resolution geophysical prospecting techniques], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 229–268." data-es="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A. y Sánchez González, J. (2024) &#x27;Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 229–268.">Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A. and Sánchez González, J. (2024) 'Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución' [Experimental forensic observation using high-resolution geophysical prospecting techniques], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 229–268.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A., &amp;amp; Sánchez González, J. (2024). Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución [Experimental forensic observation using high-resolution geophysical prospecting techniques]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 229–268). CentroGeo." data-html-es="Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A. y Sánchez González, J. (2024). Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 229–268). CentroGeo." hidden>Caccavari Garza, A., Cárdenas Soto, M., Cifuentes Nava, G., Escobedo Zenil, D., Martínez González, J. A., &amp; Sánchez González, J. (2024). Observación forense experimental utilizando técnicas de prospección geofísica de alta resolución [Experimental forensic observation using high-resolution geophysical prospecting techniques]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 229–268). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Gutiérrez Mendiola, U., González Nisino, A. and Ciclos GIP (2024) &#x27;Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada&#x27; [An electric shock can revive you; we believe it can also find you. Applied geophysics], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 269–288." data-es="Gutiérrez Mendiola, U., González Nisino, A. y Ciclos GIP (2024) &#x27;Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 269–288.">Gutiérrez Mendiola, U., González Nisino, A. and Ciclos GIP (2024) 'Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada' [An electric shock can revive you; we believe it can also find you. Applied geophysics], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 269–288.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Gutiérrez Mendiola, U., González Nisino, A., &amp;amp; Ciclos GIP. (2024). Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada [An electric shock can revive you; we believe it can also find you. Applied geophysics]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 269–288). CentroGeo." data-html-es="Gutiérrez Mendiola, U., González Nisino, A. y Ciclos GIP. (2024). Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 269–288). CentroGeo." hidden>Gutiérrez Mendiola, U., González Nisino, A., &amp; Ciclos GIP. (2024). Una descarga eléctrica te puede revivir, creemos que también te puede encontrar. Geofísica aplicada [An electric shock can revive you; we believe it can also find you. Applied geophysics]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 269–288). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Gil Meza, M., Gutiérrez Mendiola, U. and Quezada Esparza, D. (2024) &#x27;Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas&#x27; [Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 289–322." data-es="Gil Meza, M., Gutiérrez Mendiola, U. y Quezada Esparza, D. (2024) &#x27;Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 289–322.">Gil Meza, M., Gutiérrez Mendiola, U. and Quezada Esparza, D. (2024) 'Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas' [Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 289–322.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Gil Meza, M., Gutiérrez Mendiola, U., &amp;amp; Quezada Esparza, D. (2024). Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas [Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 289–322). CentroGeo." data-html-es="Gil Meza, M., Gutiérrez Mendiola, U. y Quezada Esparza, D. (2024). Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 289–322). CentroGeo." hidden>Gil Meza, M., Gutiérrez Mendiola, U., &amp; Quezada Esparza, D. (2024). Reflejos de una búsqueda: el uso del Radar de Penetración Terrestre (GPR) para la detección de inhumaciones clandestinas [Reflections of a search: the use of Ground-Penetrating Radar (GPR) for the detection of clandestine burials]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 289–322). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Alegre Mondragón, A. J. and Silván Cárdenas, J. L. (2024) &#x27;Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas&#x27; [Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 323–354." data-es="Alegre Mondragón, A. J. y Silván Cárdenas, J. L. (2024) &#x27;Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 323–354.">Alegre Mondragón, A. J. and Silván Cárdenas, J. L. (2024) 'Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas' [Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 323–354.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Alegre Mondragón, A. J., &amp;amp; Silván Cárdenas, J. L. (2024). Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas [Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 323–354). CentroGeo." data-html-es="Alegre Mondragón, A. J. y Silván Cárdenas, J. L. (2024). Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 323–354). CentroGeo." hidden>Alegre Mondragón, A. J., &amp; Silván Cárdenas, J. L. (2024). Morfología del terreno mediante fotogrametría con drones: oportunidades y limitaciones para la detección de fosas clandestinas [Terrain morphology through drone photogrammetry: opportunities and limitations for the detection of clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 323–354). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R. and Bautista Andalón, M. (2024) &#x27;Diseño y aplicación de índices espectrales para la detección de fosas clandestinas&#x27; [Design and application of spectral indices for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 355–392." data-es="Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R. y Bautista Andalón, M. (2024) &#x27;Diseño y aplicación de índices espectrales para la detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 355–392.">Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R. and Bautista Andalón, M. (2024) 'Diseño y aplicación de índices espectrales para la detección de fosas clandestinas' [Design and application of spectral indices for the detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 355–392.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R., &amp;amp; Bautista Andalón, M. (2024). Diseño y aplicación de índices espectrales para la detección de fosas clandestinas [Design and application of spectral indices for the detection of clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 355–392). CentroGeo." data-html-es="Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R. y Bautista Andalón, M. (2024). Diseño y aplicación de índices espectrales para la detección de fosas clandestinas. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 355–392). CentroGeo." hidden>Silván Cárdenas, J. L., Alegre Mondragón, A. J., Ramírez Aceves, E. D., Campos Cornejo, D. R., &amp; Bautista Andalón, M. (2024). Diseño y aplicación de índices espectrales para la detección de fosas clandestinas [Design and application of spectral indices for the detection of clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 355–392). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L. and Chávez González, T. R. (2024) &#x27;El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica&#x27; [The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 393–430." data-es="Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L. y Chávez González, T. R. (2024) &#x27;El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 393–430.">Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L. and Chávez González, T. R. (2024) 'El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica' [The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 393–430.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L., &amp;amp; Chávez González, T. R. (2024). El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica [The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 393–430). CentroGeo." data-html-es="Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L. y Chávez González, T. R. (2024). El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 393–430). CentroGeo." hidden>Quezada Godinez, S. A., Ponce Chávez, A., Silván Cárdenas, J. L., &amp; Chávez González, T. R. (2024). El calor de las personas que nos faltan: búsqueda de fosas clandestinas con apoyo de drones equipados con cámara termográfica [The warmth of the people we are missing: searching for clandestine graves with drones equipped with a thermographic camera]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 393–430). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R. and Martínez Rivera, L. M. (2024) &#x27;Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina&#x27; [Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 431–490." data-es="Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R. y Martínez Rivera, L. M. (2024) &#x27;Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 431–490.">Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R. and Martínez Rivera, L. M. (2024) 'Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina' [Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 431–490.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R., &amp;amp; Martínez Rivera, L. M. (2024). Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina [Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 431–490). CentroGeo." data-html-es="Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R. y Martínez Rivera, L. M. (2024). Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 431–490). CentroGeo." hidden>Ortega Higareda, E. M., Saucedo Aguilar, S. C., Chávez González, T. R., &amp; Martínez Rivera, L. M. (2024). Desenterrando la verdad: análisis de cambios en la firma química y características del suelo en sitios de inhumación clandestina [Unearthing the truth: analysis of changes in the chemical signature and soil characteristics at clandestine burial sites]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 431–490). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y. and Gil Meza, M. (2024) &#x27;La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas&#x27; [Life after life: forensic botany applied to the study and detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 491–536." data-es="Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y. y Gil Meza, M. (2024) &#x27;La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 491–536.">Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y. and Gil Meza, M. (2024) 'La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas' [Life after life: forensic botany applied to the study and detection of clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 491–536.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y., &amp;amp; Gil Meza, M. (2024). La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas [Life after life: forensic botany applied to the study and detection of clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 491–536). CentroGeo." data-html-es="Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y. y Gil Meza, M. (2024). La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 491–536). CentroGeo." hidden>Cuevas Guzmán, R., Baca Cruz, M. L., Robles Estrada, J. G., Salcedo García, F. Y., &amp; Gil Meza, M. (2024). La vida después de la vida: botánica forense aplicada al estudio y detección de fosas clandestinas [Life after life: forensic botany applied to the study and detection of clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 491–536). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L. and Baca Cruz, M. L. (2024) &#x27;¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas&#x27; [Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 537–576." data-es="López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L. y Baca Cruz, M. L. (2024) &#x27;¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 537–576.">López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L. and Baca Cruz, M. L. (2024) '¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas' [Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 537–576.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L., &amp;amp; Baca Cruz, M. L. (2024). ¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas [Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 537–576). CentroGeo." data-html-es="López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L. y Baca Cruz, M. L. (2024). ¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 537–576). CentroGeo." hidden>López Caro, J. B., Romero Aguilar, L. G., Navarrete Heredia, J. L., &amp; Baca Cruz, M. L. (2024). ¿Quiénes son los primeros en detectar una inhumación clandestina? Entomología forense: los insectos y su relación con las fosas clandestinas [Who are the first to detect a clandestine burial? Forensic entomology: insects and their relationship with clandestine graves]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 537–576). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Miranda Díaz, D. N. (2024) &#x27;Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem&#x27; [Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 577–600." data-es="Miranda Díaz, D. N. (2024) &#x27;Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 577–600.">Miranda Díaz, D. N. (2024) 'Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem' [Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 577–600.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Miranda Díaz, D. N. (2024). Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem [Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 577–600). CentroGeo." data-html-es="Miranda Díaz, D. N. (2024). Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 577–600). CentroGeo." hidden>Miranda Díaz, D. N. (2024). Análisis tafonómico comparativo: la deposición y su relación con la estimación del intervalo post mortem [Comparative taphonomic analysis: deposition and its relationship with the estimation of the post-mortem interval]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 577–600). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ayala Hernández, D., Padilla de Anda, A. C. and Bustamante Flores, T. de J. (2024) &#x27;Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara&#x27; [Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 601–632." data-es="Ayala Hernández, D., Padilla de Anda, A. C. y Bustamante Flores, T. de J. (2024) &#x27;Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 601–632.">Ayala Hernández, D., Padilla de Anda, A. C. and Bustamante Flores, T. de J. (2024) 'Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara' [Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 601–632.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ayala Hernández, D., Padilla de Anda, A. C., &amp;amp; Bustamante Flores, T. de J. (2024). Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara [Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 601–632). CentroGeo." data-html-es="Ayala Hernández, D., Padilla de Anda, A. C. y Bustamante Flores, T. de J. (2024). Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 601–632). CentroGeo." hidden>Ayala Hernández, D., Padilla de Anda, A. C., &amp; Bustamante Flores, T. de J. (2024). Simulación de fosas clandestinas como estrategia didáctica en la formación del científico forense: participación del estudiantado de la Licenciatura en Ciencias Forenses en el proyecto de vinculación entre la COBUPEJ y la Universidad de Guadalajara [Simulation of clandestine graves as a teaching strategy in the training of forensic scientists: participation of Forensic Science undergraduate students in the collaboration project between COBUPEJ and the University of Guadalajara]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 601–632). CentroGeo.</p>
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
            <div class="bk-cite-label"><span data-en="Cite this chapter" data-es="Cómo citar este capítulo">Cite this chapter</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Chávez González, T. R., Jardel Peláez, E. J. and Quezada Godinez, S. A. (2024) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas&#x27; [Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 633–666." data-es="Chávez González, T. R., Jardel Peláez, E. J. y Quezada Godinez, S. A. (2024) &#x27;Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas&#x27;, en V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 633–666.">Chávez González, T. R., Jardel Peláez, E. J. and Quezada Godinez, S. A. (2024) 'Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas' [Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives], in V. H. Ávila Barrientos, T. R. Chávez González and J. L. Silván Cárdenas (eds.) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo, pp. 633–666.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Chávez González, T. R., Jardel Peláez, E. J., &amp;amp; Quezada Godinez, S. A. (2024). Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas [Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp;amp; J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 633–666). CentroGeo." data-html-es="Chávez González, T. R., Jardel Peláez, E. J. y Quezada Godinez, S. A. (2024). Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas. En V. H. Ávila Barrientos, T. R. Chávez González y J. L. Silván Cárdenas (Eds.), &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt; (pp. 633–666). CentroGeo." hidden>Chávez González, T. R., Jardel Peláez, E. J., &amp; Quezada Godinez, S. A. (2024). Interpretar la naturaleza para encontrar a quienes nos faltan: integración de un estudio multidisciplinario y perspectivas [Interpreting nature to find those who are missing: integration of a multidisciplinary study and perspectives]. In V. H. Ávila Barrientos, T. R. Chávez González, &amp; J. L. Silván Cárdenas (Eds.), <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em> (pp. 633–666). CentroGeo.</p>
          </div>
        </div>
      </details>
        <div class="bk-empty" hidden data-en="No chapters match that search." data-es="Ningún capítulo coincide con esa búsqueda.">No chapters match that search.</div>
      </div>
      <div class="bk-full">
        <div class="bk-full-text"><span class="bk-full-title" data-en="The complete book" data-es="El libro completo">The complete book</span><span class="bk-full-meta" data-en="Volume 1 · PDF · 704 pp · 33 MB" data-es="Volumen 1 · PDF · 704 págs. · 33 MB">Volume 1 · PDF · 704 pp · 33 MB</span></div>
        <div class="bk-acts"><a class="bk-btn bk-btn-dl" href="/files/libro-vol1/interpretar-la-naturaleza-vol1-completo.pdf" download><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg><span class="" data-en="Download PDF" data-es="Descargar PDF">Download PDF</span></a><a class="bk-btn bk-btn-ghost" href="/files/libro-vol1/interpretar-la-naturaleza-vol1-completo.pdf" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg><span class="" data-en="Open in browser" data-es="Abrir en el navegador">Open in browser</span></a></div>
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
            <div class="bk-cite-label"><span data-en="The whole volume" data-es="El volumen completo">The whole volume</span><span class="bk-cite-tools"><span class="bk-styles" role="group" aria-label="Citation style"><button type="button" class="bk-style" data-style="harvard" aria-pressed="true">Harvard</button><button type="button" class="bk-style" data-style="apa" aria-pressed="false">APA</button></span><button type="button" class="bk-copy" data-copy-whole data-en="Copy" data-es="Copiar">Copy</button></span></div>
            <p class="bk-cite-text" data-en="Ávila Barrientos, V. H., Chávez González, T. R. and Silván Cárdenas, J. L. (eds.) (2024) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo." data-es="Ávila Barrientos, V. H., Chávez González, T. R. y Silván Cárdenas, J. L. (eds.) (2024) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo.">Ávila Barrientos, V. H., Chávez González, T. R. and Silván Cárdenas, J. L. (eds.) (2024) Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas. Ciudad de México: CentroGeo.</p>
            <p class="bk-cite-text bk-cite-apa" data-html-en="Ávila Barrientos, V. H., Chávez González, T. R., &amp;amp; Silván Cárdenas, J. L. (Eds.). (2024). &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt;. CentroGeo." data-html-es="Ávila Barrientos, V. H., Chávez González, T. R. y Silván Cárdenas, J. L. (Eds.). (2024). &lt;em&gt;Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas&lt;/em&gt;. CentroGeo." hidden>Ávila Barrientos, V. H., Chávez González, T. R., &amp; Silván Cárdenas, J. L. (Eds.). (2024). <em>Interpretar la naturaleza para encontrar a quienes nos faltan: ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas</em>. CentroGeo.</p>
          </div>
        </div>
      </details>
      </div>
      </div>
      </div><!-- /bk-shelf -->

    </section>

    <!-- ARTICLES -->
    <section class="pub-section bk-scope" id="articles">
      <div class="pub-section-header">
        <h2 class="pub-title" id="title-articles">Articles</h2>
        <p class="pub-lede" data-en="Research papers, book chapters and interviews." data-es="Artículos de investigación, capítulos de libro y entrevistas.">Research papers, book chapters and interviews.</p>
      </div>

<div class="pub-grid pub-grid--articles">
        <article class="pub-card pub-card--article" data-kind="interview">
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
        </article>

        <article class="pub-card pub-card--article" data-kind="peer">
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
        </article>

        <article class="pub-card pub-card--article" data-kind="peer">
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
        </article>

        <article class="pub-card pub-card--article" data-kind="chapter">
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
        </article>
      </div>
    </section>

    <!-- BLOGS -->
    <section class="pub-section bk-scope" id="blogs">
      <div class="pub-section-header">
        <h2 class="pub-title" id="title-blogs">Blogs and Insights</h2>
        <p class="pub-lede" data-en="Essays and news stories about FOUND’s work." data-es="Ensayos y notas sobre el trabajo de FOUND.">Essays and news stories about FOUND’s work.</p>
      </div>

      <div class="pub-grid pub-grid--blogs">
        <article class="pub-card pub-card--blog">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-ethics.jpg" alt="A woman wrapped in flowers standing in a field of marigolds" loading="lazy">
          </div>
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
        </article>

        <article class="pub-card pub-card--blog">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-peace.jpg" alt="Gloved hands holding bone fragments from which a seedling has grown" loading="lazy">
          </div>
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
        </article>

        <article class="pub-card pub-card--blog">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-uwe.jpg" alt="A drone controller showing a thermal image alongside an aerial view of an experimental site" loading="lazy">
          </div>
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
        </article>

        <article class="pub-card pub-card--blog">
          <div class="pub-thumb">
            <img src="/images/pub-thumb-drones.jpg" alt="Painting of a mother holding a baby, flanked by drones against a background of roses" loading="lazy">
          </div>
          <div class="pub-card-topline">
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
          <span class="pub-go"><span data-en="Read" data-es="Leer">Read</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg></span>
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
          'book-title': 'Biological, physical and earth sciences applied to the detection of clandestine burials',
          'book-series': 'Interpreting Nature to Locate Those We Are Missing · Volume 1',
          'book-meta': '2024 · ISBN: 978-607-59992-1-0',
          'book-desc': 'This volume brings together biological, physical, and earth sciences to design and test methods for detecting clandestine graves.',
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
          'book-title': 'Ciencias biológicas, físicas y de la tierra aplicadas a la detección de inhumaciones clandestinas',
          'book-series': 'Interpretar la naturaleza para encontrar a quienes nos faltan · Volumen 1',
          'book-meta': '2024 · ISBN: 978-607-59992-1-0',
          'book-desc': 'Este volumen reúne ciencias biológicas, físicas y de la Tierra para diseñar y probar métodos de detección de fosas clandestinas.',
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
        'title-book','book-title','book-series','book-meta','book-desc',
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

        /* the books and highlights swap their own strings (second script below) */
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
    var STYLES = {en:'Citation style', es:'Estilo de cita'};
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
      /* the cover opens the same disclosure as the bar */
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
    [].slice.call(document.querySelectorAll('.hl-block')).forEach(function(h){ h.classList.add('bk-js'); });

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
        [].slice.call(sec.querySelectorAll('.bk-styles')).forEach(function(g){ g.setAttribute('aria-label', STYLES[lang]); });
        sec.classList.toggle('bk-es', lang === 'es');
      });
      vols.forEach(function(v){ v.classList.toggle('bk-es', lang === 'es'); });
      syncs.forEach(function(f){ f(); });
    }

    function copy(text, btn){
      var ok = function(){
        btn.textContent = DONE[lang];
        btn.classList.add('is-done');
        setTimeout(function(){ btn.textContent = btn.getAttribute('data-' + lang) || 'Copy'; btn.classList.remove('is-done'); }, 1600);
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
      var btn = ev.target.closest ? ev.target.closest('.bk-scope .bk-copy') : null;
      if(!btn) return;
      ev.preventDefault();
      var box = btn.closest('.bk-cite') || btn.closest('.bk-how-item');
      var text = box ? box.querySelector('.bk-cite-text:not([hidden])') : null;
      if(text) copy(text.textContent.trim(), btn);
    });
    /* Harvard / APA: each citation keeps its own choice; the language switch does not touch it */
    document.addEventListener('click', function(ev){
      var btn = ev.target.closest ? ev.target.closest('.bk-scope .bk-style') : null;
      if(!btn) return;
      var box = btn.closest('.bk-cite') || btn.closest('.bk-how-item');
      var apa = btn.getAttribute('data-style') === 'apa';
      [].slice.call(box.querySelectorAll('.bk-style')).forEach(function(b){
        b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
      });
      [].slice.call(box.querySelectorAll('.bk-cite-text')).forEach(function(p){
        p.hidden = p.classList.contains('bk-cite-apa') !== apa;
      });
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
