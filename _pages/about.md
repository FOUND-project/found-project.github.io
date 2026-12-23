---
permalink: /
title:
author_profile: false
classes: wide home-full
redirect_from:
  - /about/
  - /about.html
  - /how-to-help/
---
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:ital,opsz,wght@0,9..40,300..800;1,9..40,300..800&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{
  --primary-green:#2d5f4d;--dark-green:#1e4034;--light-green:#4a8c73;
  --accent-green:#e8f5f0;--gold-accent:#d4af37;
  --text-dark:#121212;--text-medium:#3f3f3f;--text-light:#6b6b6b;
  --border-light:rgba(15,23,42,0.10);
  --shadow-sm:0 2px 10px rgba(15,23,42,.06);--shadow-md:0 10px 28px rgba(15,23,42,.10);--shadow-lg:0 18px 48px rgba(15,23,42,.14);
  --transition-smooth:cubic-bezier(.4,0,.2,1);
  --radius-lg:22px;--radius-md:18px;--radius-sm:14px;
  --shell-max:1860px;--shell-pad:clamp(.85rem,2.2vw,2rem);
  --font-display:'DM Serif Display',Georgia,'Times New Roman',serif;
  --font-body:'DM Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;
  --font-mono:'JetBrains Mono','SFMono-Regular','Consolas','Liberation Mono','Menlo',monospace;
}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}html{scroll-behavior:auto!important}}
body{font-family:var(--font-body);color:var(--text-dark);line-height:1.7;background:#fff;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background-image:radial-gradient(900px 520px at 18% 18%,rgba(232,245,240,.55) 0%,transparent 60%),radial-gradient(820px 520px at 82% 10%,rgba(212,175,55,.10) 0%,transparent 62%),url("/images/found-bg.svg");background-repeat:no-repeat;background-size:cover;background-position:center;opacity:0.14;transform:translateZ(0)}
@media(prefers-reduced-motion:reduce){body::before{transform:none}}
html{scroll-behavior:smooth}
*:focus-visible{outline:3px solid rgba(74,140,115,.55);outline-offset:2px;border-radius:10px}
.page,#main,.initial-content,.page__inner-wrap,.page__content,.archive{max-width:100%!important;width:100%!important;float:none!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
body.reveal-ready .reveal{opacity:0;transform:translateY(24px);transition:opacity .6s var(--transition-smooth),transform .6s var(--transition-smooth)}
body.reveal-ready .reveal.is-visible{opacity:1;transform:translateY(0)}
body.reveal-ready .reveal-delay-2{transition-delay:.18s}
.lang-toggle{position:absolute;top:1.4rem;right:calc(var(--shell-pad) + 1.75rem);display:inline-flex;gap:.45rem;z-index:3}
.lang-btn{border:1.5px solid rgba(255,255,255,.4);background:rgba(255,255,255,.08);color:rgba(255,255,255,.75);padding:.35rem .95rem;border-radius:999px;font-size:.78rem;font-weight:700;font-family:var(--font-mono);letter-spacing:.09em;text-transform:uppercase;cursor:pointer;backdrop-filter:blur(10px);transition:transform .2s var(--transition-smooth),background .2s var(--transition-smooth),box-shadow .2s var(--transition-smooth),border-color .2s var(--transition-smooth)}
.lang-btn:hover{background:rgba(255,255,255,.16);transform:translateY(-1px);box-shadow:0 8px 22px rgba(0,0,0,.18);border-color:rgba(255,255,255,.7);color:#fff}
.lang-btn.active{background:rgba(255,255,255,.95);color:var(--dark-green);border-color:rgba(255,255,255,.95);box-shadow:0 0 0 1px rgba(0,0,0,.08),0 10px 26px rgba(0,0,0,.12);transform:translateY(-1px)}
.project-logo{width:110px;height:auto;border-radius:18px;box-shadow:0 14px 32px rgba(0,0,0,.45);border:1px solid rgba(255,255,255,.75);background:rgba(255,255,255,.06);padding:8px;flex-shrink:0}
.project-title{font-size:clamp(2.8rem,6.5vw,5rem);font-weight:900;color:#fff;letter-spacing:.08em;line-height:1.06;text-shadow:0 10px 30px rgba(0,0,0,.28);font-family:var(--font-body)}
.project-subtitle{font-size:clamp(1.15rem,2.5vw,1.6rem);font-weight:400;color:rgba(232,245,240,.85);font-family:var(--font-display);font-style:italic;letter-spacing:.02em;line-height:1.55;max-width:980px;margin:0 auto;text-align:center;text-shadow:0 6px 18px rgba(0,0,0,.22);padding:0 var(--shell-pad)}
.title-accent{color:var(--gold-accent)}
.word-carousel{margin-top:.2rem;width:100%;display:flex;align-items:center;justify-content:center;min-height:1.35em}
.hero-word{display:block;font-size:clamp(1.9rem,4.4vw,3rem);font-weight:900;letter-spacing:-.02em;color:var(--primary-green);text-shadow:0 10px 28px rgba(15,23,42,.10);white-space:nowrap;text-align:center;transition:opacity .28s var(--transition-smooth),transform .28s var(--transition-smooth);opacity:1;transform:translateY(0);font-family:var(--font-display);font-style:italic}
.hero-word.fading-out{opacity:0;transform:translateY(-8px)}
.hero-word.fading-in{opacity:0;transform:translateY(8px)}
.featured-pub-card{display:inline-flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:.55rem;width:360px;max-width:100%;padding:1.15rem 1.5rem 1.25rem;border-radius:22px;letter-spacing:normal;line-height:1.6;font-weight:400;background:linear-gradient(135deg,rgba(255,255,255,.96) 0%,rgba(253,248,232,.92) 100%);border:1px solid rgba(212,175,55,.4);box-shadow:var(--shadow-md);text-decoration:none;text-align:left;position:relative;isolation:isolate;overflow:hidden;transition:transform .25s var(--transition-smooth),box-shadow .25s var(--transition-smooth),border-color .25s var(--transition-smooth)}
.page__content a.featured-pub-card,.archive a.featured-pub-card{text-decoration:none}
.featured-row{display:flex;align-items:stretch;justify-content:center;gap:.75rem;flex-wrap:wrap}
.featured-pub-vid{aspect-ratio:1200/630;position:relative;background:#0b1f18}
.featured-pub-vid video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.featured-fig{width:740px;max-width:100%;aspect-ratio:400/224;align-self:center;background:transparent;border-radius:22px;overflow:hidden;border:1px solid rgba(212,175,55,.4);box-shadow:var(--shadow-md);position:relative;display:block;transition:transform .25s var(--transition-smooth),box-shadow .25s var(--transition-smooth)}
.featured-fig video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;display:block}
.featured-pub-img{display:block;width:100%;border-radius:12px;overflow:hidden;border:1px solid rgba(212,175,55,.35);background:#fff;margin-bottom:.15rem}
.featured-pub-img img{display:block;width:100%;height:auto;margin:0;max-width:none}
.featured-pub-card::before{content:'';position:absolute;left:0;top:0;bottom:0;width:4px;background:linear-gradient(180deg,var(--gold-accent),rgba(212,175,55,.25))}
.featured-pub-card:hover{transform:translateY(-3px);box-shadow:var(--shadow-lg);border-color:rgba(212,175,55,.7)}
.featured-pub-eyebrow{display:inline-flex;align-items:center;gap:.4rem;font-family:var(--font-mono);font-size:.66rem;font-weight:700;letter-spacing:.14em;line-height:1.5;text-transform:uppercase;color:#8a6d00}
.featured-pub-title{font-family:var(--font-body);font-size:1.05rem;font-weight:750;color:var(--dark-green);line-height:1.55;letter-spacing:.005em}
.featured-pub-meta{font-size:.8rem;color:var(--text-light);font-weight:500;line-height:1.55;letter-spacing:.01em}
.featured-pub-link{font-family:var(--font-mono);font-size:.68rem;font-weight:700;letter-spacing:.1em;line-height:1.5;text-transform:uppercase;color:var(--primary-green);display:inline-flex;align-items:center;gap:.35rem;margin-top:.2rem;transition:gap .2s var(--transition-smooth)}
.featured-pub-card:hover .featured-pub-link{gap:.5rem;color:var(--dark-green)}
.hero-description{font-size:clamp(1.06rem,2.4vw,1.3rem);color:var(--text-medium);max-width:920px;line-height:1.85;font-weight:450}
.hero-description strong{color:var(--primary-green);font-weight:750;background:linear-gradient(120deg,rgba(232,245,240,.95) 0%,transparent 100%);padding:.08rem .32rem;border-radius:6px}
@keyframes cueBob{0%,100%{transform:translateY(0)}50%{transform:translateY(4px)}}
/* ===== TIMELINE ===== */
.timeline-section{position:relative;overflow:hidden;padding:clamp(2.25rem,5vw,3.75rem) 0 clamp(1rem,2vw,1.5rem);background:radial-gradient(1100px 560px at 18% 0%,rgba(74,140,115,.22) 0%,transparent 58%),radial-gradient(900px 520px at 86% 100%,rgba(212,175,55,.13) 0%,transparent 62%),linear-gradient(180deg,#0b1c16 0%,#0e2a1f 46%,#0b1c16 100%);isolation:isolate;scroll-margin-top:1rem}
.timeline-section::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(232,245,240,.05) 0 1px,transparent 1px 28px),repeating-linear-gradient(0deg,rgba(232,245,240,.04) 0 1px,transparent 1px 28px);mask-image:radial-gradient(circle at 50% 48%,black 0%,black 52%,transparent 86%);-webkit-mask-image:radial-gradient(circle at 50% 48%,black 0%,black 52%,transparent 86%);opacity:.55;pointer-events:none;z-index:0}
.tl-inner{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad);position:relative;z-index:2}
.tl-head{display:flex;flex-direction:column;align-items:center;text-align:center;gap:.6rem}
.tl-eyebrow{display:inline-flex;align-items:center;gap:.5rem;padding:.32rem .95rem;border-radius:999px;font-size:.7rem;font-weight:750;letter-spacing:.16em;text-transform:uppercase;color:var(--gold-accent);background:rgba(212,175,55,.09);border:1px solid rgba(212,175,55,.28);font-family:var(--font-mono)}
.tl-eyebrow::before{content:'';width:6px;height:6px;border-radius:50%;background:var(--gold-accent);box-shadow:0 0 9px rgba(212,175,55,.65)}
.tl-sub{max-width:820px;font-size:clamp(1rem,2.1vw,1.14rem);line-height:1.78;color:rgba(232,245,240,.72)}
.tl-filters{display:flex;flex-wrap:wrap;justify-content:center;gap:.45rem;margin-top:.15rem}
.tl-chip{font-family:var(--font-mono);font-size:.78rem;font-weight:700;letter-spacing:.09em;color:rgba(232,245,240,.72);background:rgba(255,255,255,.06);border:1px solid rgba(232,245,240,.18);padding:.4rem 1rem;border-radius:999px;cursor:pointer;transition:transform .22s var(--transition-smooth),background .22s var(--transition-smooth),color .22s var(--transition-smooth),border-color .22s var(--transition-smooth),box-shadow .22s var(--transition-smooth)}
.tl-chip:hover{transform:translateY(-2px);color:#fff;border-color:rgba(212,175,55,.55);background:rgba(255,255,255,.12)}
.tl-chip.is-active{background:linear-gradient(135deg,var(--gold-accent),#f0d478);color:#0b1c16;border-color:transparent;box-shadow:0 10px 26px rgba(212,175,55,.28)}
.tl-stage{position:relative;z-index:2;margin-top:clamp(.6rem,1.3vw,.95rem)}
.tl-viewport{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scrollbar-width:none;cursor:grab;overscroll-behavior-x:contain}
.tl-viewport::-webkit-scrollbar{display:none}
.tl-viewport.is-dragging{cursor:grabbing}
.tl-track{position:relative;display:flex;align-items:stretch;width:max-content;min-height:478px;padding:0 var(--shell-pad)}
.tl-item::before,.tl-year::before{content:'';position:absolute;left:0;right:0;top:50%;height:2px;margin-top:-1px;background:rgba(212,175,55,.82);box-shadow:0 0 10px rgba(212,175,55,.22);z-index:0;pointer-events:none}
.tl-group{display:contents}
.tl-year{position:relative;flex:0 0 auto;width:clamp(104px,10vw,146px);display:flex;align-items:center;justify-content:center;z-index:3;border:none;background:none;padding:0;margin:0;font:inherit;color:inherit;cursor:pointer;-webkit-appearance:none;appearance:none}
.tl-year-pill{position:relative;z-index:1;display:inline-flex;align-items:center;gap:.4rem;font-family:var(--font-mono);font-weight:700;font-size:clamp(.92rem,1.9vw,1.12rem);letter-spacing:.13em;color:#0b1c16;background:linear-gradient(135deg,var(--gold-accent),#f0d478);padding:.4rem .8rem;border-radius:999px;box-shadow:0 12px 28px rgba(0,0,0,.4),0 0 0 4px rgba(11,28,22,.55);transition:transform .25s var(--transition-smooth),box-shadow .25s var(--transition-smooth)}
.tl-year:hover .tl-year-pill{transform:translateY(-2px);box-shadow:0 16px 34px rgba(0,0,0,.45),0 0 0 4px rgba(11,28,22,.55)}
.tl-leaf{width:15px;height:18px;flex:0 0 auto;color:#173d2f;display:block}
.tl-year-count,.tl-year-chev{display:none}
.tl-item{position:relative;flex:0 0 360px;z-index:1}
.tl-track.tl-anim .tl-card,.tl-track.tl-anim .tl-stem,.tl-track.tl-anim .tl-dot{opacity:0}
.tl-track.tl-anim .tl-item.is-in .tl-card,.tl-track.tl-anim .tl-item.is-in .tl-stem,.tl-track.tl-anim .tl-item.is-in .tl-dot{opacity:1}
.tl-dot{position:absolute;left:50%;top:50%;width:13px;height:13px;margin:-6.5px 0 0 -6.5px;border-radius:50%;background:var(--gold-accent);box-shadow:0 0 0 4px rgba(11,28,22,.95),0 0 16px rgba(212,175,55,.6);z-index:3;transition:transform .3s var(--transition-smooth),box-shadow .3s var(--transition-smooth),opacity .5s var(--transition-smooth)}
.tl-item[data-soon="1"] .tl-dot{background:rgba(11,28,22,.95);border:2px solid var(--gold-accent);box-shadow:0 0 0 4px rgba(11,28,22,.95)}
.tl-item:hover .tl-dot,.tl-item:focus-within .tl-dot{transform:scale(1.45);box-shadow:0 0 0 4px rgba(11,28,22,.95),0 0 26px rgba(212,175,55,.85)}
.tl-stem{position:absolute;left:50%;width:2px;margin-left:-1px;z-index:1;transition:opacity .5s var(--transition-smooth);background:linear-gradient(180deg,rgba(212,175,55,.6),rgba(212,175,55,.1))}
.tl-up .tl-stem{bottom:50%;height:40px}
.tl-down .tl-stem{top:50%;height:40px;background:linear-gradient(0deg,rgba(212,175,55,.6),rgba(212,175,55,.1))}
.tl-card{position:absolute;left:.6rem;right:.6rem;background:rgba(255,255,255,.055);border:1px solid rgba(232,245,240,.14);border-radius:16px;padding:.7rem .9rem .8rem;backdrop-filter:blur(10px);box-shadow:0 14px 36px rgba(0,0,0,.3);z-index:2;transition:transform .3s var(--transition-smooth),border-color .3s var(--transition-smooth),background .3s var(--transition-smooth),box-shadow .3s var(--transition-smooth),opacity .5s var(--transition-smooth)}
.tl-up .tl-card{bottom:calc(50% + 40px)}
.tl-down .tl-card{top:calc(50% + 40px)}
.tl-item[data-soon="1"] .tl-card{border-style:dashed;border-color:rgba(212,175,55,.42);background:rgba(212,175,55,.05)}
.tl-item:hover .tl-card,.tl-item:focus-within .tl-card{transform:translateY(-5px);border-color:rgba(212,175,55,.55);background:rgba(255,255,255,.11);box-shadow:0 22px 48px rgba(0,0,0,.42)}
.tl-meta{display:flex;align-items:center;flex-wrap:wrap;gap:.4rem;margin-bottom:.35rem}
.tl-month{font-family:var(--font-mono);font-size:.68rem;font-weight:700;letter-spacing:.15em;color:var(--gold-accent)}
.tl-kind{font-family:var(--font-mono);font-size:.6rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;padding:.16rem .52rem;border-radius:999px;border:1px solid currentColor;opacity:.92}
.tl-kind[data-kind="field"]{color:#8fd6b4}
.tl-kind[data-kind="tech"]{color:#7cc4dd}
.tl-kind[data-kind="inst"]{color:#b9cfe6}
.tl-kind[data-kind="media"]{color:#e8c766}
.tl-kind[data-kind="award"]{color:#f0a878}
.tl-kind[data-kind="research"]{color:#c3b0e8}
.tl-soon{font-family:var(--font-mono);font-size:.58rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#0b1c16;background:var(--gold-accent);padding:.14rem .5rem;border-radius:999px}
.tl-text{font-size:.93rem;line-height:1.45;color:rgba(255,255,255,.93);font-weight:500}
.tl-controls{display:flex;align-items:center;gap:1rem;margin-top:.6rem}
.tl-nav{flex:0 0 auto;width:44px;height:44px;border-radius:50%;border:1px solid rgba(232,245,240,.22);background:rgba(255,255,255,.07);color:rgba(232,245,240,.9);font-size:1.1rem;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:transform .22s var(--transition-smooth),background .22s var(--transition-smooth),border-color .22s var(--transition-smooth),opacity .22s ease}
.tl-nav:hover:not(:disabled){transform:translateY(-2px);background:rgba(212,175,55,.18);border-color:rgba(212,175,55,.6);color:#fff}
.tl-nav:disabled{opacity:.26;cursor:default}
.tl-progress{flex:1;height:3px;border-radius:999px;background:rgba(232,245,240,.14);overflow:hidden}
.tl-progress-bar{display:block;height:100%;width:0;border-radius:999px;background:linear-gradient(90deg,var(--light-green),var(--gold-accent));transition:width .16s linear}
.tl-hint{margin-top:1rem;text-align:center;font-family:var(--font-mono);font-size:.74rem;letter-spacing:.05em;color:rgba(232,245,240,.5);line-height:1.6}
.tl-hint-m{display:none}
@media(max-width:860px){
  .tl-viewport{overflow-x:hidden;overflow-y:visible;cursor:auto;padding:0 var(--shell-pad)}
  .tl-track{flex-direction:column;width:100%;min-height:0;padding:0}
  .tl-item::before,.tl-year::before,.tl-track::before{display:none}
  .tl-year{width:100%;justify-content:flex-start;margin:.5rem 0 .35rem;padding:.3rem 0;cursor:pointer}
  .tl-year-pill{width:100%;justify-content:flex-start;gap:.55rem;padding:.55rem .9rem;box-shadow:0 10px 22px rgba(0,0,0,.4),0 0 0 4px rgba(11,28,22,.55)}
  .tl-year-num{flex:0 0 auto}
  .tl-year-count{display:inline-flex;align-items:center;justify-content:center;min-width:1.5rem;height:1.5rem;padding:0 .4rem;border-radius:999px;background:rgba(11,28,22,.82);color:#f0d478;font-size:.68rem;letter-spacing:.04em}
  .tl-year-chev{display:inline-flex;margin-left:auto;font-size:.9rem;line-height:1;transition:transform .3s var(--transition-smooth)}
  .tl-year-chev::before{content:'\25BE'}
  .tl-year[aria-expanded="true"] .tl-year-chev{transform:rotate(180deg)}
  .tl-group{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem;overflow:hidden;max-height:0;opacity:0;transition:max-height .45s var(--transition-smooth),opacity .3s ease}
  .tl-group.is-open{max-height:3000px;opacity:1}
  .tl-item{flex:0 0 auto;width:100%;padding:0}
  .tl-track.tl-anim .tl-card,.tl-track.tl-anim .tl-stem,.tl-track.tl-anim .tl-dot{opacity:1}
  .tl-up .tl-card,.tl-down .tl-card{position:relative;top:auto;bottom:auto;left:0;right:0;height:100%;padding:.6rem .65rem .7rem;border-radius:12px}
  .tl-meta{gap:.3rem;margin-bottom:.28rem}
  .tl-month{font-size:.6rem;letter-spacing:.1em}
  .tl-kind{font-size:.52rem;padding:.1rem .38rem;letter-spacing:.06em}
  .tl-soon{font-size:.52rem;padding:.1rem .38rem}
  .tl-text{font-size:.81rem;line-height:1.38}
  .tl-stem,.tl-dot{display:none}
  .tl-controls{display:none}
  .tl-hint{display:none}
  .tl-hint-m{display:block}
}
/* ===== TEAM BAR ===== */
.content-section{padding:clamp(2.5rem,5vw,4.25rem) 0;border-bottom:1px solid var(--border-light);position:relative;scroll-margin-top:2rem}
.content-section:last-of-type{border-bottom:none}
.section-container{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad)}
.section-divider{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad)}
.section-divider hr{border:none;height:1px;background:linear-gradient(90deg,transparent,rgba(45,95,77,.12),rgba(212,175,55,.08),rgba(45,95,77,.12),transparent)}
h2{font-size:clamp(1.85rem,4vw,2.85rem);font-weight:400;font-family:var(--font-display);color:var(--dark-green);margin-bottom:1.35rem;letter-spacing:0;position:relative;padding-bottom:1rem;line-height:1.25}
h2::after{content:'';position:absolute;bottom:0;left:0;width:60px;height:3px;background:linear-gradient(90deg,var(--gold-accent),rgba(212,175,55,.25));border-radius:999px}
.dual-sections-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:clamp(2rem,4vw,3rem)}
.dual-column{min-width:0}
#technologies{background:radial-gradient(circle at 20% 15%,rgba(232,245,240,.75) 0%,transparent 52%),radial-gradient(circle at 80% 0%,rgba(212,175,55,.10) 0%,transparent 55%),linear-gradient(135deg,#f8fcfb 0%,#fff 60%);border-radius:26px;padding:clamp(1.75rem,3vw,2.5rem);border:1px solid rgba(45,95,77,.10);box-shadow:var(--shadow-md);position:relative;overflow:hidden}
#technologies::before{content:'';position:absolute;inset:-2px;background:linear-gradient(90deg,rgba(74,140,115,.12),transparent 35%,transparent 65%,rgba(74,140,115,.10));opacity:.6;pointer-events:none;mask-image:linear-gradient(to bottom,transparent,black 18%,black 82%,transparent);-webkit-mask-image:linear-gradient(to bottom,transparent,black 18%,black 82%,transparent)}
.info-list{list-style:none;padding-left:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:1rem 1.75rem;margin-top:1.25rem}
.info-list li{padding:.9rem 1rem .9rem 2.55rem;position:relative;color:var(--text-medium);font-size:clamp(.98rem,2.25vw,1.05rem);min-height:46px;display:flex;align-items:center;line-height:1.5;border-radius:var(--radius-sm);background:rgba(255,255,255,.7);border:1px solid rgba(45,95,77,.10);box-shadow:var(--shadow-sm);backdrop-filter:blur(8px);transition:transform .25s var(--transition-smooth),box-shadow .25s var(--transition-smooth),border-color .25s var(--transition-smooth),background .25s var(--transition-smooth),color .25s var(--transition-smooth)}
.info-list li::before{content:"\2713";position:absolute;left:.75rem;top:50%;transform:translateY(-50%);color:var(--light-green);font-weight:900;font-size:1.05rem;background:rgba(232,245,240,.95);width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(15,23,42,.08);transition:transform .25s var(--transition-smooth),background .25s var(--transition-smooth),color .25s var(--transition-smooth)}
.info-list li:hover{color:var(--primary-green);transform:translateY(-3px);box-shadow:var(--shadow-md);border-color:rgba(74,140,115,.45);background:#fff}
.info-list li:hover::before{transform:translateY(-50%) scale(1.08);background:var(--light-green);color:#fff}
.image-gallery{margin-top:2.15rem;display:flex;gap:clamp(.75rem,1.25vw,1.05rem);overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:.5rem 0 .75rem}
.image-gallery::-webkit-scrollbar{display:none}
.gallery-item{flex:0 0 clamp(220px,21%,380px);border-radius:18px;overflow:hidden;box-shadow:var(--shadow-md);border:1px solid rgba(45,95,77,.10);background:linear-gradient(180deg,rgba(232,245,240,.35) 0%,rgba(255,255,255,.9) 100%);position:relative;transform:translateY(0);transition:transform .35s var(--transition-smooth),box-shadow .35s var(--transition-smooth);aspect-ratio:4/5;min-height:0}
.gallery-item::after{content:'';position:absolute;inset:0;background:radial-gradient(circle at 20% 20%,rgba(212,175,55,.12) 0%,transparent 45%),linear-gradient(180deg,rgba(0,0,0,.06) 0%,transparent 45%);opacity:0;transition:opacity .35s var(--transition-smooth);pointer-events:none}
.gallery-item img{width:100%;height:100%;object-fit:cover;display:block;transform:scale(1.01);transition:transform .65s var(--transition-smooth),opacity .4s ease}
.gallery-item img.loading{opacity:0}
.gallery-item:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg)}
.gallery-item:hover::after{opacity:1}
.gallery-item:hover img{transform:scale(1.06)}
.buscadoras-section{background:radial-gradient(circle at 15% 20%,rgba(212,175,55,.10) 0%,transparent 52%),radial-gradient(circle at 85% 0%,rgba(232,245,240,.55) 0%,transparent 60%),linear-gradient(135deg,#fff8f5 0%,#fff 55%);border-radius:26px;padding:clamp(1.75rem,3vw,2.5rem);border:1px solid rgba(45,95,77,.10);box-shadow:var(--shadow-md);position:relative;overflow:hidden;display:flex;align-items:stretch}
.buscadoras-content{max-width:100%;margin:0 auto;text-align:center;padding:0 clamp(.5rem,3vw,1.25rem);background:rgba(255,255,255,.72);border-radius:22px;box-shadow:var(--shadow-sm);backdrop-filter:blur(10px);position:relative;isolation:isolate;display:flex;flex-direction:column;justify-content:space-between}
.buscadoras-content::after{content:'';position:absolute;inset:0;border-radius:22px;background:linear-gradient(135deg,rgba(232,245,240,.35) 0%,transparent 35%),radial-gradient(circle at 85% 15%,rgba(212,175,55,.10) 0%,transparent 55%);opacity:.9;pointer-events:none;z-index:0}
.buscadoras-content>*{position:relative;z-index:1}
.buscadoras-text{font-size:clamp(1.02rem,2.2vw,1.18rem);color:var(--text-medium);line-height:1.8;margin-top:.4rem}
.collab-wrap{margin-top:2rem}
.collab-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:clamp(1.1rem,2.2vw,1.8rem);margin-top:1.5rem}
.collab-card{background:#fff;border-radius:18px;box-shadow:var(--shadow-md);border:1px solid rgba(45,95,77,.10);overflow:hidden;position:relative;transition:transform .35s var(--transition-smooth),box-shadow .35s var(--transition-smooth),border-color .35s var(--transition-smooth);min-height:220px;display:flex;flex-direction:column;justify-content:space-between;isolation:isolate}
.collab-card::before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 15% 10%,rgba(232,245,240,.85) 0%,transparent 55%),radial-gradient(circle at 85% 0%,rgba(212,175,55,.12) 0%,transparent 60%);opacity:0;transition:opacity .35s ease;pointer-events:none;z-index:0}
.collab-card:hover{transform:translateY(-8px);box-shadow:var(--shadow-lg);border-color:rgba(74,140,115,.55)}
.collab-card:hover::before{opacity:1}
.collab-logo{padding:1.15rem 1.15rem .65rem;display:flex;align-items:center;justify-content:center;min-height:140px;position:relative;z-index:1}
.collab-logo img{max-width:100%;max-height:95px;width:auto;height:auto;object-fit:contain;filter:grayscale(25%) brightness(1.06);transition:transform .35s var(--transition-smooth),filter .35s var(--transition-smooth),opacity .3s ease}
.collab-img{max-height:80px;width:auto;object-fit:contain;filter:drop-shadow(0 0 1px rgba(0,0,0,.18))}
.collab-logo img.loading{opacity:0}
.collab-card:hover .collab-logo img{filter:grayscale(0%) brightness(1);transform:scale(1.04)}
.collab-meta{padding:.85rem 1.15rem 1.15rem;border-top:1px solid rgba(0,0,0,.06);background:linear-gradient(180deg,rgba(232,245,240,.25) 0%,rgba(255,255,255,.92) 100%);position:relative;z-index:1}
.collab-name{font-weight:850;color:var(--dark-green);font-size:1.02rem;line-height:1.35;letter-spacing:-.01em}
.collab-note{margin-top:.35rem;color:var(--text-light);font-size:.92rem;line-height:1.45}
.collab-card-gif .collab-logo{padding:0!important;min-height:0!important;height:168px;display:block;overflow:hidden;background:#fff}
.collab-card-gif .collab-logo img{max-height:none!important;max-width:none!important;width:100%!important;height:100%!important;object-fit:cover!important;object-position:center 25%;display:block;filter:none!important;transform:scale(1.02);transition:transform .8s var(--transition-smooth),opacity .4s ease}
.collab-card-gif .collab-logo img.loading{opacity:0}
.collab-card-gif:hover .collab-logo img{transform:scale(1.06)}
.social-section{background:radial-gradient(900px 520px at 20% 0%,rgba(232,245,240,.75) 0%,transparent 55%),linear-gradient(135deg,rgba(232,245,240,.65) 0%,#fff 68%);padding:clamp(3rem,6vw,5rem) 0;margin:0;position:relative;overflow:hidden}
.social-container{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad)}
.social-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:clamp(1.25rem,2.6vw,2.25rem);align-items:start}
.social-embed{background:#fff;border-radius:20px;padding:1.25rem;box-shadow:var(--shadow-lg);display:flex;align-items:center;justify-content:center;min-height:420px;border:1px solid rgba(45,95,77,.12);overflow:hidden;position:relative;transition:transform .35s var(--transition-smooth),box-shadow .35s var(--transition-smooth),border-color .35s var(--transition-smooth)}
.social-embed:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg);border-color:rgba(74,140,115,.50)}
.iframe-container{position:relative;width:100%;max-width:560px;overflow:hidden;border-radius:16px;border:1px solid rgba(15,23,42,.08);box-shadow:0 10px 30px rgba(15,23,42,.08)}
.iframe-container iframe{width:100%;border:0;display:block;height:880px}
.footer{text-align:center;padding:clamp(3.5rem,7vw,5.5rem) 0;margin-top:0;border-top:none;background:radial-gradient(800px 400px at 50% 0%,rgba(74,140,115,.10) 0%,transparent 55%),linear-gradient(180deg,#0e2a1f 0%,#0b1c16 100%);position:relative;overflow:hidden}
.footer-content{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad)}
.footer em{font-size:clamp(1.22rem,3vw,1.65rem);color:rgba(232,245,240,.82);font-weight:400;font-family:var(--font-display);font-style:italic;letter-spacing:.02em;line-height:1.6;display:inline-block;max-width:100%}
.footer-line{width:60px;height:1.5px;background:linear-gradient(90deg,transparent,rgba(212,175,55,.45),transparent);border:none;margin:1.25rem auto 0}
.footer-figure{margin:clamp(1.9rem,4vw,2.9rem) auto 0;max-width:min(680px,94%);border-radius:var(--radius-lg);overflow:hidden;position:relative;border:1px solid rgba(212,175,55,.28);box-shadow:0 26px 64px rgba(0,0,0,.5);background:#0b1c16;line-height:0}
.footer-figure img{width:100%;height:auto;display:block;transform:scale(1.005);transition:transform .9s var(--transition-smooth),opacity .5s ease}
.footer-figure img.loading{opacity:0}
.footer-figure::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,28,22,.30) 0%,transparent 26%,transparent 74%,rgba(11,28,22,.45) 100%);pointer-events:none}
.footer-figure:hover img{transform:scale(1.04)}
@media(max-width:768px){.touch-zoomable{cursor:zoom-in}}
@media(max-width:900px){.copro-grid{grid-template-columns:1fr}}
@media(max-width:768px){.page,#main,.initial-content,.page__inner-wrap,.page__content,.archive{width:100%!important}.lang-toggle{top:.9rem}.hero{padding:1.5rem 0 1.75rem}.hero-text{max-width:100%;gap:1.1rem}.animated-tagline{flex-direction:column;align-items:center;gap:.45rem}.tagline-pill{padding:.75rem 1.25rem .9rem;max-width:100%;border-radius:26px}.tagline-pill span#hero-tagline-static{font-size:clamp(1.6rem,6.4vw,2.1rem)}.hero-word{font-size:clamp(1.7rem,6.4vw,2.2rem)}.featured-pub-card{width:100%;align-items:center;text-align:center;padding:1rem 1.2rem 1.1rem}.featured-row{width:100%}.featured-fig{width:100%;aspect-ratio:400/224}.featured-pub-card::before{width:100%;height:4px;top:0;left:0;bottom:auto;background:linear-gradient(90deg,var(--gold-accent),rgba(212,175,55,.25))}.collab-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:.6rem;margin-top:1.1rem}.collab-card{min-height:0;box-shadow:var(--shadow-sm);border-radius:14px}.collab-logo{min-height:58px;padding:.6rem .5rem .35rem}.collab-logo img{max-height:44px}.collab-card-gif .collab-logo{height:88px}.collab-meta{padding:.45rem .55rem .6rem}.collab-name{font-size:.76rem;line-height:1.3;letter-spacing:0}.collab-note{display:none}#collab-note-eaaf{display:block;font-size:.68rem;line-height:1.35;margin-top:.25rem}.social-grid{grid-template-columns:1fr}.social-embed{min-height:auto;box-shadow:var(--shadow-sm)}.iframe-container iframe{height:520px}.project-logo{width:80px}}
@media(max-width:480px){.iframe-container iframe{height:430px}}
.collab-img.fth{filter:brightness(0) saturate(100%) invert(9%) sepia(6%) saturate(512%) hue-rotate(94deg) brightness(95%) contrast(96%)}
.collab-img.labco{filter:brightness(0) saturate(100%) invert(9%) sepia(6%) saturate(512%) hue-rotate(94deg) brightness(95%) contrast(96%)}
.gif-strip{padding:clamp(1.4rem,3vw,2.4rem) 0 0;position:relative;overflow:hidden;border-top:1px solid var(--border-light);background:radial-gradient(900px 520px at 15% 10%,rgba(232,245,240,.85) 0%,transparent 55%),radial-gradient(820px 520px at 85% 0%,rgba(212,175,55,.10) 0%,transparent 60%),linear-gradient(135deg,#f8fcfb 0%,#ffffff 65%);isolation:isolate}
.gif-strip::before{content:'';position:absolute;inset:-2px;background:repeating-linear-gradient(90deg,rgba(45,95,77,.10) 0px,rgba(45,95,77,.10) 1px,transparent 1px,transparent 18px),repeating-linear-gradient(0deg,rgba(74,140,115,.08) 0px,rgba(74,140,115,.08) 1px,transparent 1px,transparent 22px);opacity:.22;pointer-events:none;mask-image:radial-gradient(circle at 60% 50%,black 0%,black 55%,transparent 78%);-webkit-mask-image:radial-gradient(circle at 60% 50%,black 0%,black 55%,transparent 78%);z-index:0;animation:circuitDrift 14s linear infinite}
.gif-strip::after{content:'';position:absolute;inset:0;background:radial-gradient(600px 320px at 70% 50%,rgba(74,140,115,.18) 0%,transparent 60%),radial-gradient(520px 280px at 30% 70%,rgba(212,175,55,.12) 0%,transparent 62%);opacity:.55;pointer-events:none;z-index:0}
.gif-strip-inner{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad);position:relative;z-index:1;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(.55rem,1.2vw,.9rem);align-items:stretch}
.gs-panel{border-radius:var(--radius-md);overflow:hidden;border:1px solid rgba(45,95,77,.14);box-shadow:var(--shadow-md);position:relative;background:linear-gradient(135deg,rgba(232,245,240,.8),rgba(255,255,255,.9));transform:translateY(0);transition:transform .4s var(--transition-smooth),box-shadow .4s var(--transition-smooth)}
.gs-panel-main,.gs-panel-side{aspect-ratio:4/3}
.gs-panel::before{content:attr(data-label);position:absolute;bottom:.65rem;left:.65rem;z-index:2;font-size:.68rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:rgba(14,40,30,.62);backdrop-filter:blur(8px);padding:.22rem .65rem;border-radius:999px;border:1px solid rgba(255,255,255,.22);opacity:0;transform:translateY(4px);transition:opacity .3s ease,transform .3s ease;pointer-events:none;font-family:var(--font-mono)}
.gs-panel:hover::before{opacity:1;transform:translateY(0)}
.gs-panel:hover{transform:translateY(-5px);box-shadow:var(--shadow-lg)}
.gs-panel img,.gs-panel video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;transform:scale(1.01);transition:transform .75s var(--transition-smooth),opacity .4s ease}
.gs-panel img.loading{opacity:0}
.gs-panel:hover img,.gs-panel:hover video{transform:scale(1.05)}
.gs-panel-side::after{content:'';position:absolute;top:.55rem;right:.55rem;width:8px;height:8px;background:var(--gold-accent);border-radius:50%;box-shadow:0 0 0 2px rgba(255,255,255,.55);animation:livePulse 2.2s ease-in-out infinite;z-index:2}
@keyframes livePulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.55;transform:scale(1.35)}}
.gif-strip-caption{position:relative;z-index:2;margin:clamp(.55rem,1.2vw,.85rem) 0 0;padding:clamp(.55rem,1.2vw,.85rem) var(--shell-pad);background:rgba(11,28,22,0.82);backdrop-filter:blur(12px);border-top:1px solid rgba(74,140,115,.22)}
.gif-caption-inner{max-width:var(--shell-max);margin:0 auto;display:flex;flex-wrap:wrap;align-items:baseline;gap:.55rem 1.1rem;font-size:clamp(.78rem,1.5vw,.88rem);color:rgba(232,245,240,.78);font-family:var(--font-mono);line-height:1.6}
.gif-caption-tag{color:var(--gold-accent);font-weight:700;letter-spacing:.04em;font-size:clamp(.8rem,1.6vw,.92rem);white-space:nowrap}
.gif-caption-brace{color:rgba(74,140,115,.9);font-weight:400}
.gif-caption-divider{color:rgba(74,140,115,.5);font-size:1rem;font-family:inherit;flex-shrink:0}
.gif-caption-item{font-family:var(--font-body);font-size:clamp(.8rem,1.5vw,.88rem);color:rgba(232,245,240,.72);letter-spacing:.01em}
.gif-caption-item strong{color:rgba(232,245,240,.95);font-weight:650}
@keyframes circuitDrift{0%{transform:translate3d(0,0,0)}100%{transform:translate3d(-40px,18px,0)}}
@media(min-width:701px) and (max-width:1050px){.gif-strip-inner{grid-template-columns:repeat(2,minmax(0,1fr))}.gif-strip-inner>.gs-panel:nth-child(5){grid-column:1/-1;aspect-ratio:16/9}}
@media(min-width:701px){.gif-strip-inner .belt-clone{display:none}}
@media(max-width:700px){.gif-strip-inner{display:flex;overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scrollbar-width:none}.gif-strip-inner::-webkit-scrollbar{display:none}.gif-strip-inner .gs-panel{flex:0 0 78%;aspect-ratio:16/10}}
.stats-ribbon{padding:clamp(1.5rem,3vw,2.2rem) 0;background:radial-gradient(700px 350px at 50% 50%,rgba(232,245,240,.45) 0%,transparent 60%),linear-gradient(180deg,#f7fbfa 0%,#fff 100%);position:relative}
.stats-ribbon-inner{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad);display:flex;justify-content:center;gap:clamp(2rem,5vw,5rem);flex-wrap:wrap}
.stat-item{text-align:center;min-width:120px}
.stat-number{font-size:clamp(2rem,4.5vw,3.2rem);font-weight:900;color:var(--dark-green);font-family:var(--font-body);letter-spacing:-.03em;line-height:1.1;font-variant-numeric:tabular-nums}
.stat-number .stat-plus{color:var(--gold-accent);font-weight:700}
.stat-label{font-size:.72rem;color:var(--text-light);margin-top:.3rem;letter-spacing:.05em;text-transform:uppercase;font-weight:700;font-family:var(--font-mono)}
.stat-divider{width:1px;background:linear-gradient(180deg,transparent,rgba(45,95,77,.15),transparent);align-self:stretch}
@media(max-width:600px){.stats-ribbon-inner{gap:1.5rem 2rem}.stat-divider{display:none}}
.trailer-section{position:relative;overflow:hidden;padding:clamp(3rem,6vw,5rem) 0;background:radial-gradient(1000px 500px at 50% 40%,rgba(212,175,55,.10) 0%,transparent 55%),linear-gradient(180deg,#0e2a1f 0%,#0b1c16 50%,#0e2a1f 100%);isolation:isolate}
.trailer-section::before{content:'';position:absolute;inset:0;background:radial-gradient(600px 300px at 20% 30%,rgba(74,140,115,.12) 0%,transparent 55%),radial-gradient(600px 300px at 80% 70%,rgba(212,175,55,.08) 0%,transparent 55%);pointer-events:none;z-index:0}
.trailer-section::after{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,transparent 10%,rgba(212,175,55,.35),var(--gold-accent),rgba(212,175,55,.35),transparent 90%);opacity:.7;z-index:1}
.trailer-container{max-width:1000px;margin:0 auto;padding:0 var(--shell-pad);position:relative;z-index:1;text-align:center}
.trailer-eyebrow{display:inline-flex;align-items:center;gap:.5rem;padding:.3rem .85rem;border-radius:999px;font-size:.72rem;font-weight:750;letter-spacing:.14em;text-transform:uppercase;color:var(--gold-accent);background:rgba(212,175,55,.08);border:1px solid rgba(212,175,55,.25);margin-bottom:1.2rem;font-family:var(--font-mono)}
.trailer-eyebrow::before{content:'';width:6px;height:6px;border-radius:50%;background:var(--gold-accent);box-shadow:0 0 8px rgba(212,175,55,.5)}
.trailer-title{font-size:clamp(1.8rem,4.5vw,3rem);font-weight:400;font-family:var(--font-display);color:#fff;margin-bottom:.6rem;letter-spacing:0;line-height:1.2;text-shadow:0 8px 24px rgba(0,0,0,.3)}
.trailer-subtitle{font-size:clamp(1rem,2.2vw,1.2rem);color:rgba(232,245,240,.65);margin-bottom:clamp(1.5rem,3vw,2.5rem);max-width:700px;margin-left:auto;margin-right:auto;line-height:1.7;font-weight:400}
.trailer-embed-wrapper{position:relative;width:100%;max-width:900px;margin:0 auto;border-radius:var(--radius-lg);overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.08);border:1px solid rgba(74,140,115,.20);background:#000;transition:transform .4s var(--transition-smooth),box-shadow .4s var(--transition-smooth)}
.trailer-embed-wrapper:hover{transform:translateY(-4px);box-shadow:0 32px 72px rgba(0,0,0,.55),0 0 0 1px rgba(212,175,55,.15)}
.trailer-embed-responsive{position:relative;padding-bottom:56.25%;height:0;overflow:hidden}
.trailer-embed-responsive iframe{position:absolute;top:0;left:0;width:100%;height:100%;border:0}
.zoom-lightbox{position:fixed;inset:0;z-index:10000;background:rgba(0,0,0,.92);display:flex;align-items:center;justify-content:center;padding:1rem;cursor:zoom-out;animation:zoomIn .2s ease}
.zoom-lightbox img,.zoom-lightbox video{max-width:100%;max-height:100%;object-fit:contain;border-radius:6px}
.zoom-close{position:fixed;top:max(1rem,env(safe-area-inset-top));right:1rem;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.4);background:rgba(0,0,0,.55);color:#fff;font-size:1.7rem;line-height:1;cursor:pointer}
@keyframes zoomIn{from{opacity:0}to{opacity:1}}
.trailer-facade{position:absolute;inset:0;width:100%;height:100%;padding:0;margin:0;border:0;background:#000;cursor:pointer;display:block}
.trailer-facade img{width:100%;height:100%;object-fit:cover;display:block;opacity:.88;transition:opacity .3s ease}
.trailer-facade:hover img,.trailer-facade:focus-visible img{opacity:1}
.trailer-play{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:rgba(11,28,22,.78);border:2px solid var(--gold-accent);box-shadow:0 10px 30px rgba(0,0,0,.45);transition:transform .25s var(--transition-smooth)}
.trailer-play::after{content:'';position:absolute;left:30px;top:22px;border-style:solid;border-width:16px 0 16px 26px;border-color:transparent transparent transparent #fff}
.trailer-facade:hover .trailer-play{transform:scale(1.08)}
.trailer-caption{margin-top:1.4rem;display:flex;align-items:center;justify-content:center;gap:.8rem;flex-wrap:wrap}
.trailer-caption-text{font-size:clamp(.82rem,1.6vw,.92rem);color:rgba(232,245,240,.55);font-family:var(--font-mono);letter-spacing:.03em}
.trailer-caption-divider{width:28px;height:1px;background:linear-gradient(90deg,transparent,rgba(212,175,55,.4),transparent)}
@media(max-width:768px){.trailer-section{padding:clamp(2rem,5vw,3.5rem) 0}.trailer-embed-wrapper{border-radius:var(--radius-md)}}
.copro-section{padding:clamp(2.5rem,5vw,4.25rem) 0;border-bottom:1px solid var(--border-light);position:relative;scroll-margin-top:2rem}
.copro-inner{max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad)}
.copro-eyebrow{display:inline-flex;align-items:center;gap:.5rem;padding:.3rem .85rem;border-radius:999px;font-size:.72rem;font-weight:750;letter-spacing:.14em;text-transform:uppercase;color:var(--primary-green);background:rgba(45,95,77,.07);border:1px solid rgba(45,95,77,.16);margin-bottom:1rem;font-family:var(--font-mono)}
.copro-eyebrow::before{content:'';width:6px;height:6px;border-radius:50%;background:var(--gold-accent);box-shadow:0 0 8px rgba(212,175,55,.5)}
.copro-lead{font-size:clamp(1.15rem,2.6vw,1.5rem);line-height:1.6;color:var(--text-dark);font-weight:450;max-width:920px;margin-bottom:1.1rem}
.copro-lead strong{color:var(--primary-green);font-weight:750}
.copro-body{font-size:clamp(1.02rem,2.2vw,1.15rem);line-height:1.85;color:var(--text-medium);max-width:920px;margin-bottom:1rem}
.copro-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:clamp(1.5rem,3vw,2.75rem);align-items:center;margin-top:clamp(1.75rem,3vw,2.5rem)}
.copro-quote{position:relative;border-radius:var(--radius-lg);padding:clamp(1.75rem,3vw,2.5rem) clamp(1.75rem,3vw,2.75rem);background:radial-gradient(circle at 12% 0%,rgba(212,175,55,.10) 0%,transparent 55%),linear-gradient(135deg,#0e2a1f 0%,#0b1c16 100%);overflow:hidden;isolation:isolate;box-shadow:var(--shadow-lg)}
.copro-quote::before{content:'\201C';position:absolute;top:-.35em;left:.28em;font-family:var(--font-display);font-size:8rem;line-height:1;color:rgba(212,175,55,.22);pointer-events:none;z-index:0}
.copro-quote-text{position:relative;z-index:1;font-family:var(--font-display);font-style:italic;font-size:clamp(1.3rem,2.6vw,1.7rem);line-height:1.5;color:#fff;letter-spacing:.01em;margin-bottom:1.1rem}
.copro-quote-attr{position:relative;z-index:1;font-family:var(--font-mono);font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:rgba(212,175,55,.85);font-weight:700}
.copro-quote-fig{margin:0}
.copro-quote .copro-ethics{position:relative;z-index:1;margin:clamp(1.25rem,2.4vw,1.75rem) 0 0;padding-top:clamp(1rem,2vw,1.35rem);border-top:1px solid rgba(212,175,55,.25);font-size:clamp(1.02rem,2vw,1.15rem);line-height:1.7;font-weight:500;color:rgba(255,255,255,.92)}
.copro-ethics-lead{font-style:italic;font-weight:700;color:#8fd3b4}
.copro-ex{position:relative;z-index:1;margin-top:clamp(1.25rem,2.4vw,1.75rem);border-top:1px solid rgba(212,175,55,.25);padding-top:clamp(1rem,2vw,1.35rem)}
.copro-ex-sum{display:flex;align-items:center;gap:1rem;cursor:pointer;list-style:none}
.copro-ex-sum::-webkit-details-marker{display:none}
.copro-ex-heads{display:block;flex:1 1 auto;min-width:0}
.copro-ex-chev{flex:0 0 auto;width:34px;height:34px;border-radius:50%;border:1px solid rgba(212,175,55,.55);background:rgba(212,175,55,.12);position:relative;transition:transform .25s var(--transition-smooth),background .2s ease}
.copro-ex-chev::after{content:'';position:absolute;left:11px;top:9px;width:9px;height:9px;border-right:2px solid var(--gold-accent);border-bottom:2px solid var(--gold-accent);transform:rotate(45deg)}
.copro-ex-sum:hover .copro-ex-chev{background:rgba(212,175,55,.25)}
.copro-ex[open] .copro-ex-chev{transform:rotate(180deg)}
.copro-ex[open] .copro-example-text{animation:bkOpen .3s ease}
.copro-example-label{display:block;font-family:var(--font-mono);font-size:.7rem;font-weight:750;letter-spacing:.12em;text-transform:uppercase;color:rgba(212,175,55,.85);margin-bottom:.4rem}
.copro-example-title{display:block;font-size:clamp(1.05rem,2vw,1.2rem);font-weight:750;color:#fff;line-height:1.4;letter-spacing:-.005em}
.copro-example-text{font-size:clamp(.98rem,1.8vw,1.06rem);line-height:1.8;color:rgba(232,245,240,.85);margin:.9rem 0 0}
.copro-example-text strong{color:#fff;font-weight:700}
.fwos{margin-top:clamp(2.5rem,4vw,3.5rem)}
.fwos-title{font-size:clamp(1.4rem,3vw,2rem);font-weight:400;font-family:var(--font-display);color:var(--dark-green);margin-bottom:1.25rem;line-height:1.25}
.fwos-figure{width:100%;max-width:980px;margin:0 auto;display:block}
.fwos-figure svg{width:100%;height:auto;display:block;overflow:visible}
.fwos-links line{stroke-dasharray:8 10;animation:fwosFlow 1.4s linear infinite}
@keyframes fwosFlow{to{stroke-dashoffset:-36}}
.fwos-node{animation:fwosFloat 6s ease-in-out infinite}
.fwos-node-2{animation-delay:-1.5s}.fwos-node-3{animation-delay:-3s}.fwos-node-4{animation-delay:-4.5s}
@keyframes fwosFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.fwos-dot{transform-box:fill-box;transform-origin:center;animation:fwosDot 2.4s ease-in-out infinite}
@keyframes fwosDot{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.35);opacity:.7}}
.fwos-pulse{transform-box:fill-box;transform-origin:center;animation:fwosPulse 3.2s ease-out infinite}
@keyframes fwosPulse{0%{transform:scale(1);opacity:.7}100%{transform:scale(1.45);opacity:0}}
@media(prefers-reduced-motion:reduce){.fwos-sparks{display:none}}
.buscadoras-knowledge{text-align:left;max-width:640px;margin:1.6rem auto 1.4rem}
.buscadoras-belt{margin:1.6rem 0 .2rem}
.buscadoras-belt-row{display:flex;align-items:flex-start;gap:clamp(.55rem,1.2vw,.9rem);margin:1.6rem 0 .2rem}
.buscadoras-belt-row .buscadoras-belt{flex:1 1 auto;min-width:0;margin:0;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 32px);mask-image:linear-gradient(90deg,transparent 0,#000 32px)}
.belt-still{flex:0 0 auto;margin:.5rem 0 0;height:calc(max(200px,calc((min(100vw,var(--shell-max)) - 2*var(--shell-pad) - 4*clamp(.55rem,1.2vw,.9rem))/5))*.75);aspect-ratio:400/224;border-radius:18px;overflow:hidden;box-shadow:var(--shadow-md);border:1px solid rgba(212,175,55,.4);background:#0b1f18;position:relative}
.belt-still video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;display:block}
/* photo belts use the gif strip's panel size: a fifth of the shell at 4:3 */
#technologies .image-gallery,.buscadoras-belt{gap:clamp(.55rem,1.2vw,.9rem)}
#technologies .gallery-item,.buscadoras-belt .gallery-item{aspect-ratio:4/3;flex-basis:max(200px,calc((min(100vw,var(--shell-max)) - 2*var(--shell-pad) - 4*clamp(.55rem,1.2vw,.9rem))/5))}
.buscadoras-section .buscadoras-text,.buscadoras-section .copro-body{max-width:none}
@media(min-width:901px){
  .buscadoras-content{text-align:left;padding:clamp(1.5rem,3vw,2.5rem)}
  .buscadoras-knowledge{max-width:none;margin:1.25rem 0 0}
}
.buscadoras-ethics{margin-top:.9rem}
.ethics-heads{display:flex;flex-direction:column;gap:.3rem;min-width:0}
.ethics-sub{font-size:clamp(.9rem,1.6vw,1rem);font-weight:400;line-height:1.55;color:var(--text-medium)}
.bk-videos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(1rem,2vw,1.6rem);margin:1.4rem 0 1.2rem}
.bk-video{margin:0;display:block;width:100%}
.bk-video-frame{position:relative;width:100%;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#000;box-shadow:var(--shadow-md)}
.bk-video-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.bk-video figcaption{font-family:var(--font-body);margin:.7rem 0 0;padding:0;text-align:left;font-size:.95rem;line-height:1.65;color:var(--text-medium)}
.bk-video figcaption strong{color:var(--dark-green)}
@media(max-width:700px){.bk-videos{grid-template-columns:1fr}}
.buscadoras-content .buscadoras-standard{margin:1.75rem 0 .25rem;padding:.2rem 0 .2rem 1.1rem;border-left:3px solid var(--gold-accent);font-size:clamp(1.02rem,2vw,1.15rem);line-height:1.75;font-weight:600;color:var(--dark-green);text-align:left}
.buscadoras-knowledge .copro-lead{max-width:none;margin-bottom:0;display:flex;align-items:center;gap:.7rem;cursor:pointer;list-style:none;padding:.85rem 1.1rem;border-radius:14px;background:rgba(232,245,240,.55);border:1px solid rgba(45,95,77,.14);transition:background .2s ease,border-color .2s ease}
.buscadoras-knowledge .copro-lead::-webkit-details-marker{display:none}
.buscadoras-knowledge .copro-lead:hover{background:rgba(232,245,240,.9);border-color:rgba(45,95,77,.28)}
.bk-chev{margin-left:auto;flex-shrink:0;width:30px;height:30px;border-radius:50%;background:var(--primary-green);position:relative;transition:transform .25s var(--transition-smooth)}
.bk-chev::after{content:'';position:absolute;left:10px;top:8px;width:8px;height:8px;border-right:2px solid #fff;border-bottom:2px solid #fff;transform:rotate(45deg)}
.buscadoras-knowledge[open] .bk-chev{transform:rotate(180deg)}
.buscadoras-knowledge[open] .copro-lead{margin-bottom:.9rem}
.buscadoras-knowledge[open] .copro-body{animation:bkOpen .3s ease}
@keyframes bkOpen{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
/* ===== Tlajomulco example: clickable disclosure ===== */
/* ===== Four ways of seeing: card list for small screens ===== */
.fwos-cards{display:none;list-style:none;padding:0;margin:0;gap:.7rem}
.fwos-card{background:#fff;border:1px solid rgba(45,95,77,.13);border-left:3px solid var(--gold-accent);border-radius:14px;padding:.85rem .95rem;box-shadow:var(--shadow-sm);animation:fwosCard 5s ease-in-out infinite}
.fwos-card:nth-child(2){animation-delay:1s}.fwos-card:nth-child(3){animation-delay:2s}.fwos-card:nth-child(4){animation-delay:3s}.fwos-card:nth-child(5){animation-delay:4s}
@keyframes fwosCard{0%,30%,100%{box-shadow:var(--shadow-sm);transform:translateX(0)}12%{box-shadow:-4px 0 18px rgba(212,175,55,.35),var(--shadow-sm);transform:translateX(4px)}}
.fwos-card-k{display:block;font-family:var(--font-mono);font-size:.62rem;font-weight:700;letter-spacing:.11em;color:var(--primary-green);margin-bottom:.3rem}
.fwos-card-t{display:block;font-weight:750;font-size:1rem;line-height:1.3;color:var(--dark-green)}
.fwos-card-s{display:block;font-size:.87rem;line-height:1.5;color:var(--text-medium);margin-top:.2rem}
.fwos-card-core{background:linear-gradient(135deg,#0e2a1f,#0b1c16);border-color:transparent;border-left-color:var(--gold-accent)}
.fwos-card-core .fwos-card-t{color:#fff;font-family:var(--font-display);font-style:italic;font-weight:400;font-size:1.15rem}
.fwos-card-core .fwos-card-s{color:rgba(212,175,55,.9);font-family:var(--font-mono);font-size:.68rem;letter-spacing:.08em}
/* ===== Gallery ===== */
.gallery-hint{display:none;font-family:var(--font-mono);font-size:.7rem;letter-spacing:.04em;color:var(--text-light);margin-top:1.5rem}
@media(max-width:768px){
  /* Technologies: tighter list */
  #technologies{padding:1.15rem 1rem 1.35rem;border-radius:20px}
  .info-list{gap:.5rem;margin-top:.9rem}
  .info-list li{padding:.6rem .7rem .6rem 2.2rem;min-height:0;font-size:.92rem;line-height:1.4;border-radius:12px}
  .info-list li::before{width:23px;height:23px;font-size:.85rem;left:.6rem}
  /* Gallery: the belt shows one large photo at a time */
  .gallery-hint{display:block;margin-top:1.25rem;margin-bottom:.5rem}
  .image-gallery{gap:.6rem;margin-top:0;padding:0 0 .35rem}
  .gallery-item{flex:0 0 74%;max-width:74%;aspect-ratio:4/5;border-radius:16px;box-shadow:var(--shadow-sm)}
  .buscadoras-belt{margin-top:1.2rem}
  .buscadoras-belt-row{flex-direction:column;align-items:stretch;margin-top:1.2rem}
  .buscadoras-belt-row .buscadoras-belt{width:100%;-webkit-mask-image:none;mask-image:none}
  .belt-still{width:100%;height:auto;margin:0;border-radius:16px}
  #technologies .gallery-item,.buscadoras-belt .gallery-item{flex-basis:78%;max-width:78%;aspect-ratio:16/10}
  .gallery-item::before{content:'\2922';position:absolute;right:.45rem;bottom:.45rem;z-index:2;width:27px;height:27px;display:flex;align-items:center;justify-content:center;font-size:.9rem;color:#fff;background:rgba(11,28,22,.6);border:1px solid rgba(255,255,255,.32);border-radius:9px;pointer-events:none}
  /* Coproduction reads better as one column with a tighter quote */
  .copro-quote{padding:1.25rem 1.15rem 1.35rem;border-radius:var(--radius-md)}
  .copro-quote::before{font-size:5rem;top:-.28em}
  .copro-quote-text{font-size:1.12rem;line-height:1.45;margin-bottom:.75rem}
  .copro-grid{gap:1rem;margin-top:1.25rem}
  .copro-lead{font-size:1.15rem}
  .copro-body{font-size:1rem;line-height:1.7}
  /* Four ways: swap the wide diagram for the cards */
  .fwos-figure{display:none}
  .fwos-cards{display:grid}
  .fwos{margin-top:1.75rem}
}
/* ===== Tlajomulco: preview card opens a square modal ===== */
/* ===== HOME REFRESH (Nov 2026): hero, rhythm and small-screen polish. Loaded last so it wins ties. ===== */
:root{--section-y:clamp(2.75rem,6vw,5rem);--ink-on-dark:rgba(232,245,240,.84)}
/* --- hero --- */
.home-hero{position:relative;isolation:isolate;overflow:hidden;color:#fff;padding:clamp(3.5rem,6vw,5.25rem) 0 clamp(2.75rem,5.5vw,4.75rem);background:radial-gradient(1100px 620px at 6% -10%,rgba(212,175,55,.17) 0%,transparent 58%),radial-gradient(900px 640px at 104% 108%,rgba(74,140,115,.34) 0%,transparent 60%),linear-gradient(135deg,#0b1c16 0%,#123126 44%,#1e4034 100%)}
.home-hero::before{content:'';position:absolute;inset:0;z-index:0;pointer-events:none;background:repeating-linear-gradient(90deg,rgba(232,245,240,.05) 0 1px,transparent 1px 56px),repeating-linear-gradient(0deg,rgba(232,245,240,.04) 0 1px,transparent 1px 56px);mask-image:radial-gradient(ellipse at 70% 40%,#000 0%,transparent 72%);-webkit-mask-image:radial-gradient(ellipse at 70% 40%,#000 0%,transparent 72%)}
.home-hero::after{content:'';position:absolute;left:0;right:0;bottom:0;height:1px;background:linear-gradient(90deg,transparent,rgba(212,175,55,.55),transparent);z-index:1}
.hh-inner{position:relative;z-index:1;max-width:var(--shell-max);margin:0 auto;padding:0 var(--shell-pad);display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(1.75rem,3vw,3.5rem);align-items:center}
.hh-copy{min-width:0;max-width:720px}
.hh-brand{display:flex;align-items:center;gap:1rem}
.home-hero .project-logo{width:66px;height:auto;padding:5px;border-radius:14px;box-shadow:0 10px 26px rgba(0,0,0,.4);border:1px solid rgba(255,255,255,.6)}
.home-hero .project-title{font-size:clamp(1.9rem,3vw,2.6rem);font-weight:800;letter-spacing:.14em;line-height:1;margin:0;padding:0;text-shadow:none}
.home-hero p.project-subtitle{font-size:clamp(.96rem,1.35vw,1.1rem);line-height:1.4;text-align:left;margin:.4rem 0 0;padding:0;max-width:none;text-shadow:none;color:rgba(232,245,240,.8)}
.home-hero p.hh-headline{font-family:var(--font-display);font-weight:400;font-size:clamp(2.2rem,4.3vw,4.1rem);line-height:1.08;letter-spacing:-.005em;color:#fff;margin:clamp(1.6rem,3vw,2.4rem) 0 0;text-wrap:balance}
.hh-headline .word-carousel{display:block;width:auto;min-height:1.2em;margin:0}
.home-hero .hero-word{display:inline-block;font-size:inherit;font-weight:400;letter-spacing:0;color:var(--gold-accent);text-align:left;text-shadow:none}
.home-hero p.hero-description{font-size:clamp(1.02rem,1.22vw,1.14rem);line-height:1.75;font-weight:400;color:var(--ink-on-dark);max-width:60ch;margin:1.1rem 0 0}
.home-hero .hero-description strong{background:none;padding:0;border-radius:0;color:#fff;font-weight:700}
.hh-actions{display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.75rem}
.hh-btn,.page__content a.hh-btn{display:inline-flex;align-items:center;gap:.55rem;min-height:46px;padding:.7rem 1.35rem;border-radius:999px;font-family:var(--font-mono);font-size:.76rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;transition:transform .25s var(--transition-smooth),box-shadow .25s var(--transition-smooth),background .25s var(--transition-smooth),border-color .25s var(--transition-smooth)}
.page__content a.hh-btn-primary{background:var(--gold-accent);color:#0b1c16;border:1px solid var(--gold-accent);box-shadow:0 10px 26px rgba(0,0,0,.28)}
.page__content a.hh-btn-primary:hover{background:#e3c25a;transform:translateY(-2px);color:#0b1c16}
.hh-btn .cue-arrow{display:inline-block;animation:cueBob 2.2s ease-in-out infinite}
.hh-featured{min-width:0}
.hh-featured-label{display:flex;align-items:center;gap:.9rem;font-family:var(--font-mono);font-size:.7rem;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--gold-accent);margin-bottom:.9rem}
.hh-featured-label::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,rgba(212,175,55,.5),transparent)}
.home-hero .featured-row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(.6rem,1vw,1.1rem);align-items:stretch;width:100%}
.home-hero .featured-pub-card{display:flex;width:auto;justify-content:flex-start;align-items:flex-start;text-align:left;gap:.4rem;padding:.55rem .55rem .85rem;border-radius:16px;background:#fffdf7;border:1px solid rgba(212,175,55,.45);box-shadow:0 18px 44px rgba(0,0,0,.32)}
.home-hero .featured-pub-card::before{display:none}
.home-hero .featured-pub-card:hover{transform:translateY(-4px);box-shadow:0 26px 56px rgba(0,0,0,.4)}
.home-hero .featured-pub-img{border-radius:11px;border-color:rgba(15,23,42,.08);margin-bottom:.35rem;aspect-ratio:1200/630;background:#f3efe2}
.home-hero .featured-pub-img img{height:100%;object-fit:cover}
.home-hero .featured-pub-eyebrow,.home-hero .featured-pub-title,.home-hero .featured-pub-meta,.home-hero .featured-pub-link{padding:0 .3rem}
.home-hero .featured-pub-eyebrow{font-size:.6rem;letter-spacing:.08em;align-items:baseline}
.home-hero .featured-pub-title{font-size:clamp(.9rem,1.02vw,1.08rem);line-height:1.38}
.home-hero .featured-pub-meta{font-size:.76rem;line-height:1.45}
.home-hero .featured-pub-link{margin-top:auto;padding-top:.45rem}
.home-hero .lang-toggle{top:1.15rem;right:var(--shell-pad)}
@media(min-width:1101px) and (max-width:1600px){.home-hero{padding:3rem 0 2.5rem}.hh-inner{align-items:start}.home-hero p.hh-headline{font-size:clamp(2.2rem,3.5vw,3.4rem);margin-top:1.4rem}.home-hero p.hero-description{font-size:1rem;line-height:1.65}.hh-featured{padding-top:.35rem}}
@media(max-width:1100px){.hh-inner{grid-template-columns:minmax(0,1fr);gap:2.25rem}.hh-copy{max-width:760px}}
@media(max-width:768px){.home-hero{padding:3.9rem 0 2.25rem}.home-hero .project-logo{width:54px;border-radius:12px}.hh-brand{gap:.8rem}.home-hero p.hh-headline{font-size:clamp(2rem,9.4vw,2.6rem);margin-top:1.5rem}.hh-actions{margin-top:1.4rem}.hh-btn,.page__content a.hh-btn{flex:1 1 auto;justify-content:center;padding:.7rem 1rem}.home-hero .featured-pub-card{padding:.6rem .6rem 1rem;align-items:flex-start;text-align:left}}
@media(max-width:700px){.home-hero .featured-row{grid-template-columns:minmax(0,1fr)}.home-hero .featured-pub-card{display:grid;grid-template-columns:116px minmax(0,1fr);column-gap:.6rem;row-gap:.25rem;align-content:start;padding:.6rem}.home-hero .featured-pub-img{grid-column:1;grid-row:1/span 4;align-self:start;margin:0}.home-hero .featured-pub-card>span:not(.featured-pub-img){grid-column:2}}
/* --- timeline: a milestone with a news story is one big link --- */
.page__content .tl-card a.tl-link{display:inline-block;margin-left:auto;white-space:nowrap;font-family:var(--font-mono);font-size:.64rem;font-weight:700;letter-spacing:.1em;line-height:1.5;text-transform:uppercase;text-decoration:none;color:var(--gold-accent)}
.page__content .tl-card a.tl-link::after{content:'';position:absolute;inset:0;border-radius:inherit}
.page__content .tl-card:hover a.tl-link{color:#f3dd8e}
.page__content .tl-card a.tl-link:focus-visible{outline:none}
.page__content .tl-card a.tl-link:focus-visible::after{outline:2px solid var(--gold-accent);outline-offset:2px}
/* --- stats ribbon, now directly under the hero --- */
.stats-ribbon{padding:clamp(1.4rem,2.6vw,2rem) 0;background:#fff;border-bottom:1px solid var(--border-light)}
.stats-ribbon-inner{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;justify-content:stretch}
.stats-ribbon .stat-divider{display:none}
.stats-ribbon .stat-item{min-width:0;padding:.2rem 1rem;border-left:1px solid rgba(45,95,77,.14)}
.stats-ribbon .stat-item:first-child{border-left:0}
.stats-ribbon .stat-number{font-family:var(--font-display);font-weight:400;font-size:clamp(2rem,3.6vw,3rem);letter-spacing:0}
.stats-ribbon .stat-label{letter-spacing:.1em;font-size:.68rem;line-height:1.45}
@media(max-width:600px){.stats-ribbon-inner{grid-template-columns:repeat(2,minmax(0,1fr));gap:1.1rem 0}.stats-ribbon .stat-item:nth-child(5){border-left:0}.stats-ribbon .stat-item{padding:.1rem .6rem}}
/* --- platforms strip: heading above the clips, on the light band --- */
.gif-strip{padding:clamp(2.25rem,4.5vw,3.5rem) 0}
.gif-strip-caption{background:none;backdrop-filter:none;-webkit-backdrop-filter:none;border:0;margin:0 0 clamp(1.1rem,2.2vw,1.6rem);padding:0 var(--shell-pad)}
.gif-caption-inner{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1fr) minmax(0,1fr);gap:.9rem clamp(1.25rem,3vw,2.75rem);align-items:start;font-family:var(--font-body);color:var(--text-medium)}
.gif-caption-tag{white-space:normal;color:var(--dark-green);font-family:var(--font-display);font-weight:400;font-size:clamp(1.7rem,3vw,2.3rem);letter-spacing:0;line-height:1.15}
.gif-caption-tag .gif-caption-brace{color:var(--gold-accent)}
.gif-caption-tag .gif-cap-impl{display:block;margin-top:.55rem;font-family:var(--font-mono);font-size:.78rem;font-weight:700;letter-spacing:.06em;color:var(--primary-green)}
.gif-caption-divider{display:none}
.gif-caption-item{font-size:clamp(.95rem,1.15vw,1.02rem);line-height:1.6;color:var(--text-medium);border-left:2px solid rgba(212,175,55,.75);padding-left:.95rem}
.gif-caption-item strong{color:var(--dark-green);font-weight:700}
.gs-panel{box-shadow:var(--shadow-sm)}
@media(max-width:900px){.gif-caption-inner{grid-template-columns:minmax(0,1fr)}}
.collab-card-gif .collab-logo video{width:100%;height:100%;object-fit:cover;object-position:center 25%;display:block}
/* --- rhythm: the theme gives every heading a 2em top margin, which opened ~100px of dead space above each section title --- */
.page__content h1,.page__content h2,.page__content h3{margin-top:0}
.buscadoras-content{background:none;box-shadow:none;backdrop-filter:none;-webkit-backdrop-filter:none;padding:0;border-radius:0;text-align:left}
.buscadoras-content::after{display:none}
.page__content h2{border-bottom:0}
body{padding-bottom:0!important}
.page__footer{margin-top:0!important}
.trailer-container p.trailer-subtitle{margin-left:auto;margin-right:auto}
.trailer-title::after{display:none}
/* anchors must clear the fixed masthead */
.timeline-section,.trailer-section,.content-section,.copro-section,.social-section{scroll-margin-top:84px}
/* --- media section: a heading, and one card per post instead of a card inside a card --- */
.social-head{display:flex;align-items:flex-end;justify-content:space-between;flex-wrap:wrap;gap:.5rem 1.5rem;margin-bottom:clamp(1.25rem,2.5vw,2rem)}
.social-head h2{margin-bottom:0}
.section-link,.page__content a.section-link{font-family:var(--font-mono);font-size:.74rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--primary-green);text-decoration:none;border-bottom:1px solid rgba(212,175,55,.7);padding-bottom:.2rem;transition:color .2s var(--transition-smooth),border-color .2s var(--transition-smooth)}
.page__content a.section-link:hover{color:var(--dark-green);border-color:var(--gold-accent)}
.social-section{padding:var(--section-y) 0}
.social-embed{min-height:0;padding:clamp(1rem,2vw,1.5rem);box-shadow:var(--shadow-sm);border-radius:18px;align-items:flex-start}
.social-embed:hover{transform:none;box-shadow:var(--shadow-md)}
.iframe-container{border:0;box-shadow:none;border-radius:12px;max-width:none}
.social-embed .twitter-tweet{margin:0 auto!important}
.social-embed blockquote.twitter-tweet{border-left:3px solid var(--gold-accent);padding:.25rem 0 .25rem 1.1rem;font-style:normal;color:var(--text-medium);font-size:1rem;line-height:1.7}
.social-embed blockquote.twitter-tweet p{margin:0 0 .75rem}
.page__meta{display:none}
/* --- Nov 2026 follow-up: one hero button, the knowledge block always open, the quote mark in view --- */
.buscadoras-section{scroll-margin-top:84px}
.bk-always{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.6fr);gap:clamp(1rem,3vw,2.75rem);align-items:start;text-align:left;margin:clamp(1.5rem,3vw,2.25rem) 0 clamp(1.1rem,2vw,1.5rem);padding:clamp(1.25rem,2.6vw,2rem) clamp(1.15rem,2.6vw,2.1rem);border-radius:18px;background:linear-gradient(135deg,rgba(232,245,240,.75) 0%,rgba(255,255,255,.9) 70%);border:1px solid rgba(45,95,77,.14);border-left:4px solid var(--gold-accent);box-shadow:var(--shadow-sm)}
.page__content h3.bk-always-lead{font-family:var(--font-display);font-weight:400;font-style:italic;font-size:clamp(1.55rem,3vw,2.3rem);line-height:1.2;color:var(--dark-green);margin:0;padding:0;letter-spacing:0;text-wrap:balance}
.bk-always p.bk-always-body{font-size:clamp(1rem,1.2vw,1.1rem);line-height:1.8;color:var(--text-medium);margin:0;max-width:none}
@media(max-width:820px){.bk-always{grid-template-columns:minmax(0,1fr);gap:.75rem}}
.copro-quote::before{top:.02em;left:.16em}
.copro-quote-fig{padding-top:clamp(1.9rem,3.4vw,2.9rem)}
@media(max-width:768px){.copro-quote::before{top:.04em}.copro-quote-fig{padding-top:1.7rem}}
details.bk-always{display:block}
.bk-always-sum{display:flex;align-items:center;gap:clamp(.75rem,2vw,1.25rem);cursor:pointer;list-style:none}
.bk-always-sum::-webkit-details-marker{display:none}
.bk-always-sum .bk-always-lead{flex:1 1 auto;min-width:0}
.bk-always-more{flex:0 0 auto;font-size:.78rem;font-weight:750;letter-spacing:.1em;text-transform:uppercase;color:var(--primary-green)}
.bk-always .bk-chev{margin-left:0}
.bk-always-sum:hover .bk-chev{background:var(--dark-green)}
.bk-always-sum:focus-visible{outline:2px solid var(--gold-accent);outline-offset:6px;border-radius:8px}
details.bk-always[open] .bk-chev{transform:rotate(180deg)}
details.bk-always[open] .bk-always-more{display:none}
details.bk-always[open] p.bk-always-body{margin-top:1rem;animation:bkOpen .3s ease}
/* the hero label is itself gold, so its braces go green (as on the Team intro) */
.hh-featured-label .fxb-hero{color:rgba(143,211,180,.95)}
.hh-featured-label{gap:.45rem}
@media(max-width:480px){.bk-always-more{display:none}}
/* ===== Dec 2026 design pass ===== */
/* timeline: cards interleave above and below the rail, so twice as much shows at once */
@media(min-width:861px){
.tl-track::before{content:'';position:absolute;left:0;right:0;top:50%;height:2px;margin-top:-1px;background:rgba(212,175,55,.82);box-shadow:0 0 10px rgba(212,175,55,.22);z-index:0;pointer-events:none}
.tl-item::before,.tl-year::before{display:none}
.tl-track{min-height:500px}
.tl-item{flex-basis:340px;margin-right:-164px;pointer-events:none}
.tl-year{align-self:center}
.tl-card,.tl-dot{pointer-events:auto}
.tl-group .tl-item:last-child{margin-right:-70px}
.tl-track .tl-group:last-child .tl-item:last-child{margin-right:0}
}
@media(max-width:860px){.tl-filters{display:none}}
.page__content p.tl-hint{font-size:.74rem;margin:1rem 0 0}
.page__content p.gallery-hint{font-size:.7rem;margin:1.25rem 0 0}
/* one section heading: same size, same gold rule */
.page__content .gif-caption-tag,.page__content .trailer-title,.page__content .bands h2,.page__content h2.copro-head,.page__content #collaborations h2{font-size:clamp(1.85rem,3.2vw,2.6rem)}
.page__content h2.copro-head{margin:0}
.gif-caption-tag::after{content:'';display:block;width:60px;height:3px;margin-top:.9rem;border-radius:999px;background:linear-gradient(90deg,var(--gold-accent),rgba(212,175,55,.25))}
/* full-width bands that alternate white and sage, in place of boxes inside boxes */
.content-section.bands{padding:0;border-bottom:0}
.content-section.bands>.dual-sections-grid{max-width:none;padding:0;gap:0}
.bands #technologies,.bands .buscadoras-section{margin:0;border:0;border-radius:0;box-shadow:none;padding:clamp(2.75rem,5vw,4.5rem) max(var(--shell-pad),calc((100% - var(--shell-max)) / 2 + var(--shell-pad)))}
.bands #technologies{background:#fff}
.bands #technologies::before{display:none}
.bands .buscadoras-section{background:linear-gradient(180deg,#f1f7f4 0%,#f7faf8 100%);border-block:1px solid rgba(45,95,77,.1);scroll-margin-top:70px}
.copro-section{border-bottom:0}
/* technologies: three columns by where the looking happens */
.tech-groups{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.5rem clamp(1.25rem,3vw,2.75rem);margin-top:.25rem}
.page__content p.tech-group-label{font-family:var(--font-mono);font-size:.72rem;font-weight:700;letter-spacing:.13em;line-height:1.5;text-transform:uppercase;color:var(--primary-green);margin:0;padding-bottom:.65rem;border-bottom:2px solid rgba(212,175,55,.75)}
.bands .info-list{display:block;margin:0;padding:0}
.bands .info-list li{display:block;min-height:0;margin:0;padding:.8rem 0;font-size:1rem;line-height:1.5;color:var(--text-dark);background:none;border:0;border-bottom:1px solid var(--border-light);border-radius:0;box-shadow:none;backdrop-filter:none;-webkit-backdrop-filter:none}
.bands .info-list li::before{display:none}
.bands .info-list li:hover{transform:none;box-shadow:none;background:none;color:var(--primary-green);border-color:var(--border-light)}
@media(max-width:860px){.tech-groups{grid-template-columns:minmax(0,1fr)}.bands .info-list li{padding:.6rem 0;font-size:.95rem}}
/* four ways: a subheading under coproduction, and a larger diagram */
.page__content h3.fwos-title{font-size:clamp(1.35rem,2.2vw,1.8rem);margin:0 0 1rem;padding:0;border:0}
.fwos-figure{max-width:1100px}
/* the ethics videos box lines up with the card above it; no empty strip under the closing photo */
.bands .buscadoras-knowledge{max-width:none}
.footer .footer-figure img{margin:0}
/* partners: a compact wall, with each logo sized by its shape (--h) */
#collaborations{background:linear-gradient(180deg,#f1f7f4 0%,#f7faf8 100%);border-top:1px solid rgba(45,95,77,.1);border-bottom:0}
@media(min-width:769px){
#collaborations .collab-wrap{margin-top:0}
#collaborations .collab-grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:.9rem}
#collaborations .collab-card{min-height:0;border-radius:14px;box-shadow:var(--shadow-sm)}
#collaborations .collab-card:hover{transform:translateY(-4px);box-shadow:var(--shadow-md)}
#collaborations .collab-logo{flex:0 0 auto;min-height:0;height:104px;padding:.9rem 1rem .6rem}
#collaborations .collab-logo img{height:var(--h,54px);width:auto;max-height:100%;max-width:90%;object-fit:contain}
#collaborations .collab-card-gif .collab-logo{height:104px;padding:0!important}
#collaborations .collab-card-gif .collab-logo video{height:104px}
#collaborations .collab-meta{flex:1 0 auto;padding:.6rem .8rem .75rem}
#collaborations .collab-name{font-size:.84rem;font-weight:750;line-height:1.35}
#collaborations .collab-note{font-size:.76rem;margin-top:.2rem;line-height:1.4}
}
@media(max-width:768px){#collaborations .collab-logo img{height:min(var(--h,44px),44px);width:auto;max-width:min(80%,180px);object-fit:contain}}
@media(min-width:1100px){#collaborations .collab-grid{grid-template-columns:repeat(6,minmax(0,1fr))}}
@media(min-width:1700px){#collaborations .collab-grid{grid-template-columns:repeat(8,minmax(0,1fr))}}
</style>
<!-- HERO -->
<section class="home-hero" aria-label="FOUND">
  <div class="lang-toggle" aria-label="Language selection">
    <button type="button" class="lang-btn active" data-lang="en">EN</button>
    <button type="button" class="lang-btn" data-lang="es">ES</button>
  </div>
  <div class="hh-inner">
    <div class="hh-copy">
      <div class="hh-brand">
        <img src="/images/logo_FOUND_white_greenleaf.png" alt="FOUND logo" class="project-logo" width="549" height="888" />
        <div class="hh-brand-text">
          <h1 class="project-title">FOUND</h1>
          <p class="project-subtitle" id="project-subtitle"><span class="title-accent">Interpreting Nature</span> to Locate Those Who We Are Missing</p>
        </div>
      </div>
      <p class="hh-headline" aria-label="FOUND tagline"><span id="hero-tagline-static">Using technology to</span> <span class="word-carousel"><span id="hero-word" class="hero-word">search.</span></span></p>
      <p class="hero-description" id="hero-main-text">Over 130,000 people are registered as disappeared in Mexico. Each one has a name, a story and a family searching for them. <strong>FOUND</strong> is a humanitarian programme that brings frontier technology together with the knowledge of search groups to drive systemic change and improve how governments respond.</p>
      <div class="hh-actions">
        <a class="hh-btn hh-btn-primary" href="#buscadoras" id="hero-cue">The Role of Buscadoras <span class="cue-arrow" aria-hidden="true">&#x2193;</span></a>
      </div>
    </div>
    <div class="hh-featured">
      <div class="hh-featured-label" id="hh-featured-label"><span class="fxb fxb-hero">{</span>Highlights<span class="fxb fxb-hero">}</span></div>
      <div class="featured-row">
        <a class="featured-pub-card" href="/news/#books-volumes-2-3-2026" aria-label="Featured: Volumes 2 and 3 of Interpreting Nature to Locate Those We Are Missing are out">
        <span class="featured-pub-img"><img src="/images/news_books_vol2_vol3_2026.jpg" alt="Covers of volumes 2 and 3 of Interpretar la naturaleza para encontrar a quienes nos faltan" width="1200" height="630" loading="eager"></span>
        <span class="featured-pub-eyebrow"><span aria-hidden="true">&#x2726;</span><span id="featured3-eyebrow">Featured · New books</span></span>
        <span class="featured-pub-title" id="featured3-title">Volumes 2 and 3 of <em>Interpreting Nature to Locate Those We Are Missing</em> are out</span>
        <span class="featured-pub-meta" id="featured3-meta">Free to read and download · 13 December 2026</span>
        <span class="featured-pub-link" id="featured3-link">Read more <span aria-hidden="true">&#x2192;</span></span>
        </a>
        <a class="featured-pub-card" href="/news/#bbc-newshour-2026" aria-label="Featured: FOUND on BBC Newshour, BBC World Service">
        <span class="featured-pub-img"><img src="/images/bbc_newshour_2026_card.jpg" alt="BBC Newshour, BBC World Service" width="1200" height="630" loading="eager"></span>
        <span class="featured-pub-eyebrow"><span aria-hidden="true">&#x2726;</span><span id="featured-pub-eyebrow">Featured · Radio interview</span></span>
        <span class="featured-pub-title" id="featured-pub-title">Indira Navarro and Miguel Moctezuma speak to BBC Newshour about FOUND</span>
        <span class="featured-pub-meta" id="featured-pub-meta">The Story of the Missing and an AI-assisted finding · BBC World Service · 13 December 2026</span>
        <span class="featured-pub-link" id="featured-pub-link">Read more <span aria-hidden="true">&#x2192;</span></span>
        </a>
        <a class="featured-pub-card" href="/news/#jalisco-ml-finding-2026" aria-label="Featured: Our machine learning platform contributes to finding two persons in Jalisco, Mexico">
        <span class="featured-pub-img"><img src="/images/jalisco_polygons_card_2026.jpg" alt="Search polygons proposed by machine learning, in red, over a satellite image of the site" width="840" height="441" loading="eager"></span>
        <span class="featured-pub-eyebrow"><span aria-hidden="true">&#x2726;</span><span id="featured2-eyebrow">Featured · Field search</span></span>
        <span class="featured-pub-title" id="featured2-title">Our machine learning platform contributes to finding two persons in Jalisco, Mexico</span>
        <span class="featured-pub-meta" id="featured2-meta">It works alongside a territorial aptitude model · 22 July 2026</span>
        <span class="featured-pub-link" id="featured2-link">Read more <span aria-hidden="true">&#x2192;</span></span>
        </a>
      </div>
    </div>
  </div>
</section>
<!-- STATS RIBBON -->
<section class="stats-ribbon reveal" aria-label="Key statistics">
  <div class="stats-ribbon-inner">
    <div class="stat-item"><div class="stat-number"><span class="stat-value" data-to="7">7</span><span class="stat-plus">+</span></div><div class="stat-label" id="stat-label-1">Technologies deployed</div></div>
    <div class="stat-divider"></div>
    <div class="stat-item"><div class="stat-number"><span class="stat-value" data-to="20">20</span><span class="stat-plus">+</span></div><div class="stat-label" id="stat-label-2">Institutional partners</div></div>
    <div class="stat-divider"></div>
    <div class="stat-item"><div class="stat-number"><span class="stat-value" data-to="2">2</span></div><div class="stat-label" id="stat-label-3">Countries</div></div>
    <div class="stat-divider"></div>
    <div class="stat-item"><div class="stat-number"><span class="stat-value" data-to="5">5</span></div><div class="stat-label" id="stat-label-4">Experimental sites</div></div>
  </div>
</section>
<!-- TIMELINE -->
<section class="timeline-section" id="journey" aria-label="FOUND timeline 2023 to 2027">
  <div class="tl-inner">
    <div class="tl-head reveal">
      <div class="tl-eyebrow" id="tl-eyebrow">Our journey &middot; 2023 &ndash; 2027</div>
      <p class="tl-sub" id="tl-sub">From the first experimental site in Jalisco to platforms now running inside the national search commissions of Mexico and Colombia.</p>
      <div class="tl-filters" id="tl-filters" role="group" aria-label="Jump to year">
        <button type="button" class="tl-chip is-active" data-year="2023">2023</button>
        <button type="button" class="tl-chip" data-year="2024">2024</button>
        <button type="button" class="tl-chip" data-year="2025">2025</button>
        <button type="button" class="tl-chip" data-year="2026">2026</button>
        <button type="button" class="tl-chip" data-year="2027">2027</button>
      </div>
    </div>
  </div>
  <div class="tl-stage">
    <div class="tl-viewport" id="tl-viewport" tabindex="0" role="region" aria-label="FOUND milestones, scrollable timeline">
      <div class="tl-track" id="tl-track"></div>
    </div>
  </div>
  <div class="tl-inner">
    <div class="tl-controls">
      <button type="button" class="tl-nav" id="tl-prev" aria-label="Previous milestones">&#x2190;</button>
      <div class="tl-progress" aria-hidden="true"><span class="tl-progress-bar" id="tl-bar"></span></div>
      <button type="button" class="tl-nav" id="tl-next" aria-label="Next milestones">&#x2192;</button>
    </div>
    <p class="tl-hint tl-hint-m" id="tl-hint-m">Tap a year to open its milestones</p>
  </div>
</section>
<!-- GIF STRIP -->
<section class="gif-strip" aria-label="FOUND in action">
  <div class="gif-strip-caption"><div class="gif-caption-inner">
    <span class="gif-caption-tag" id="gif-cap-tag">Platforms <span class="gif-cap-impl"><span class="gif-caption-brace">{</span>implementor: CentroGeo<span class="gif-caption-brace">}</span></span></span>
    <span class="gif-caption-divider">&middot;</span>
    <span class="gif-caption-item" id="gif-cap-1"><strong>Spectral indices</strong> &mdash; Identifying substances linked to disappearances via satellite and drone imagery, and when they were present.</span>
    <span class="gif-caption-divider">&middot;</span>
    <span class="gif-caption-item" id="gif-cap-2"><strong>Clandestine sites location</strong> &mdash; AI that finds what was meant to stay hidden.</span>
  </div></div>
  <div class="gif-strip-inner belt" data-belt-mobile>
    <div class="gs-panel gs-panel-side touch-zoomable" data-label="Experimental site"><video poster="/images/site_360.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Experimental site"><source src="/images/site_360.webm" type="video/webm"><source src="/images/site_360.mp4" type="video/mp4"></video></div>
    <div class="gs-panel gs-panel-main touch-zoomable" data-label="Spectral indices, clandestine crematoriums, substance detection"><video poster="/images/ndai5.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Spectral indices over a search area"><source src="/images/ndai5.webm" type="video/webm"><source src="/images/ndai5.mp4" type="video/mp4"></video></div>
    <div class="gs-panel gs-panel-side touch-zoomable" data-label="Satellite analysis, time series"><video poster="/images/areas_de_busqueda.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Satellite spectral time-series analysis of search areas"><source src="/images/areas_de_busqueda.webm" type="video/webm"><source src="/images/areas_de_busqueda.mp4" type="video/mp4"></video></div>
    <div class="gs-panel gs-panel-side touch-zoomable" data-label="Clandestine space detection"><video poster="/images/clandestine_space.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Spectral detection of clandestine sites using satellite imagery"><source src="/images/clandestine_space.webm" type="video/webm"><source src="/images/clandestine_space.mp4" type="video/mp4"></video></div>
    <div class="gs-panel gs-panel-side touch-zoomable" data-label="3D model of site of finding"><video poster="/images/final_finding_july_2026.jpg" autoplay muted loop playsinline aria-label="3D model of site of finding"><source src="/images/final_finding_july_2026.webm" type="video/webm"><source src="/images/final_finding_july_2026.mp4" type="video/mp4"></video></div>
  </div>
</section>
<!-- ===== DOCUMENTARY TRAILER ===== -->
<section class="trailer-section reveal" id="documentary" aria-label="FOUND documentary trailer">
  <div class="trailer-container">
    <div class="trailer-eyebrow" id="trailer-eyebrow">Documentary</div>
    <h2 class="trailer-title" id="trailer-title" style="color:#fff;padding-bottom:0;margin-bottom:.6rem">Watch the Trailer</h2>
    <p class="trailer-subtitle" id="trailer-subtitle">The story of families, science, and the search for those who are missing.</p>
    <div class="trailer-embed-wrapper">
      <div class="trailer-embed-responsive">
        <button type="button" class="trailer-facade" data-yt="hbo9H4yj1VQ" aria-label="Play the FOUND documentary trailer"><img src="https://i.ytimg.com/vi/hbo9H4yj1VQ/hqdefault.jpg" alt="" loading="lazy"><span class="trailer-play" aria-hidden="true"></span></button>
        <noscript><iframe src="https://www.youtube-nocookie.com/embed/hbo9H4yj1VQ?playsinline=1&amp;rel=0" title="FOUND Documentary Trailer" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></noscript>
      </div>
    </div>
    <div class="trailer-caption">
      <span class="trailer-caption-text" id="trailer-caption-text">FOUND Documentary</span>
      <span class="trailer-caption-divider"></span>
      <span class="trailer-caption-text">2026</span>
    </div>
  </div>
</section>
<!-- TECHNOLOGIES + BUSCADORAS -->
<section class="content-section bands">
  <div class="section-container dual-sections-grid">
    <div class="dual-column">
      <section id="technologies">
        <h2 id="tech-title">FOUND<span class="fxb">{</span>in Action<span class="fxb">}</span></h2>
        <div class="tech-groups">
          <div class="tech-group">
            <p class="tech-group-label" id="tech-group-1">From air and space</p>
            <ul class="info-list">
              <li id="tech-item-1">Multispectral &amp; Hyperspectral Imaging</li>
              <li id="tech-item-2">Airborne LiDAR</li>
              <li id="tech-item-5">Satellite Spectral Analysis</li>
            </ul>
          </div>
          <div class="tech-group">
            <p class="tech-group-label" id="tech-group-2">On and under the ground</p>
            <ul class="info-list">
              <li id="tech-item-3">Seismic Noise Interferometry (TIRSA)</li>
              <li id="tech-item-4">Electrical Resistivity Tomography, Conductivimetry</li>
              <li id="tech-item-6">Forensic Entomology, Botany, Territorial Analysis, Soil Science</li>
            </ul>
          </div>
          <div class="tech-group">
            <p class="tech-group-label" id="tech-group-3">Analysis and exchange</p>
            <ul class="info-list">
              <li id="tech-item-ml">Machine Learning</li>
              <li id="tech-item-kx">Knowledge Exchanges with local search collectives and authorities</li>
            </ul>
          </div>
        </div>
        <p class="gallery-hint" id="gallery-hint">Tap to enlarge</p>
        <div class="image-gallery belt" data-belt>
          <div class="gallery-item touch-zoomable"><img src="/images/jalisco_espacio_clandestino_2026.jpg" alt="Espacio Clandestino: search polygons proposed by machine learning, in red over satellite imagery of a site in Jalisco" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/jalisco_drone_multispectral_2026.jpg" alt="Multispectral drone image of a site in Jalisco: the anomaly that led to the finding shows in red and orange" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/heatmap-site-analysis.jpg" alt="Heatmap over satellite imagery marking numbered points of interest across a search site" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/field-search-platform-laptop.jpg" alt="Searching families and officials at a field site, with the search platform open on a laptop in the foreground" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/knowledge-exchange-workshop.jpg" alt="Knowledge exchange workshop: participants at computers following a geospatial search platform on a projected screen" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/aerial-search-site.jpg" alt="Aerial image of a search area with two marked points of interest" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/assets/WhatsApp%20Image%202025-03-22%20at%2019.03.01.jpeg" alt="Advanced field equipment setup" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/2.jpeg" alt="Community collaboration in search efforts" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/assets/WhatsApp%20Image%202025-03-22%20at%2019.01.47%20(3).jpeg" alt="Specialised search tools and equipment" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/3.jpeg" alt="Field research and data collection" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/WhatsApp%20Image%202024-07-30%20at%2021.40.57.jpeg" alt="Team collaboration during field operations" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/web/layers.jpg" alt="Technology deployment in field" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/IMG-20231204-WA0038.jpg" alt="Field operations and search activities" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/WhatsApp%20Image%202024-12-02%20at%2018.42.17.jpeg" alt="Search team in action" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/assets/WhatsApp%20Image%202025-03-22%20at%2019.01.44.jpeg" alt="Search methodology in practice" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/hyperspectral%20from%20presentation.png" alt="Hyperspectral analysis output" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/pigs_aerial.jpg" alt="Aerial view of experimental calibration site" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/drone-flight-fog.jpg" alt="Survey drone flying low over a field site in the fog" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          <div class="gallery-item touch-zoomable"><img src="/images/ndai5-time-series-anomaly.jpg" alt="Sentinel-2 NDAI5 time series for one point, 2017 to 2026, with a single sharp spike on 29 March 2019" style="object-fit:contain;background:#fff" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
        </div>
      </section>
    </div>
    <div class="dual-column">
      <section class="buscadoras-section" id="buscadoras">
        <div class="buscadoras-content">
          <div class="buscadoras-head">
            <h2 id="buscadoras-title">The Role of Buscadoras</h2>
            <p class="buscadoras-text hero-description" id="buscadoras-text">Women-led collectives are at the heart of FOUND's work. They have reshaped the national conversation on disappearance and justice. Their search practices, born from lived experience, are vital forensic knowledge. Alongside them, FOUND listens, learns, and incorporates their methods into our technological efforts.</p>
          </div>
          <div class="buscadoras-belt-row">
          <figure class="belt-still"><video poster="/images/tree_of_hope_oxford_2026.jpg" autoplay muted loop playsinline aria-label="Portraits of disappeared people hanging from a Tree of Hope in Oxford"><source src="/images/tree_of_hope_oxford_2026.webm" type="video/webm"><source src="/images/tree_of_hope_oxford_2026.mp4" type="video/mp4"></video></figure>
          <div class="image-gallery belt buscadoras-belt" data-belt>
            <div class="gallery-item touch-zoomable"><img src="/images/buscadoras-circle-of-tools.jpg" alt="Searching mothers gathered in a circle around their shovels and probes before a search" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
            <div class="gallery-item touch-zoomable"><img src="/images/web/plant-hands.jpg" alt="Buscadoras hands with plants symbolising hope and remembrance" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
            <div class="gallery-item touch-zoomable"><img src="/images/buscadora-in-the-field.jpg" alt="A searching mother with a probe in the scrubland, wearing a shirt with the photo of her disappeared son" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
            <div class="gallery-item touch-zoomable"><img src="/images/buscadoras-search-with-authorities.jpg" alt="Searching families and authorities examining a site beside an adobe wall" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
            <div class="gallery-item touch-zoomable"><img src="/images/buscadoras-vigil.jpg" alt="Families holding a vigil on the steps of a theatre with framed portraits of their disappeared loved ones" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
            <div class="gallery-item touch-zoomable"><img src="/images/buscadoras-digging.jpg" alt="Searching mothers digging with pickaxes and shovels beside a wall" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
            <div class="gallery-item touch-zoomable"><img src="/images/buscadoras-walking-street.jpg" alt="A search collective walking down a street of abandoned houses carrying shovels and probes" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
            <div class="gallery-item touch-zoomable"><img src="/images/buscadoras-field-search.jpg" alt="A search collective walking across an open field during a search" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div>
          </div>
          </div>
          <details class="bk-always">
            <summary class="bk-always-sum"><h3 class="bk-always-lead" id="copro-lead">The knowledge was already there.</h3><span class="bk-always-more" id="copro-more">Read more</span><span class="bk-chev" aria-hidden="true"></span></summary>
            <p class="bk-always-body" id="copro-body">For years, searching mothers have walked hills, ranches, abandoned houses and countless roads across Mexico. They learned to read the earth with a precision no book or scientist taught them: that disturbed soil looks different, that certain flowers bloom where or when they shouldn't, that vegetation changes colour where the ground holds extra nutrients as a result of the presence of buried bodies. This is, in effect, forensic knowledge; a practice of citizen science. FOUND begins by listening, learning, and building the place where this knowledge can sit at the same table as science, context analysis, and the institutions responsible for the search.</p>
          </details>
          <details class="buscadoras-knowledge buscadoras-ethics">
            <summary class="copro-lead buscadoras-lead"><span class="ethics-heads"><strong id="ethics-sum">Ethics in their own words (videos)</strong><span class="ethics-sub" id="ethics-sub">Care as a research topic, a methodology and a practice, and what makes an encounter with a searching family feel like care rather than extraction.</span></span><span class="bk-chev" aria-hidden="true"></span></summary>
            <p class="copro-body buscadoras-body" id="ethics-intro">These videos were part of a keynote at the Schwarzman Centre for the Humanities, University of Oxford, at the invitation of FOUND and the Oxford Latin American Graduate Network. June 2026.</p>
            <div class="bk-videos">
              <figure class="bk-video">
                <div class="bk-video-frame"><button type="button" class="trailer-facade" data-yt="OyoscaPt_Gk" data-title="Maestra Guille, University of Oxford, June 2026" aria-label="Play: Maestra Guille, University of Oxford, June 2026"><img src="https://i.ytimg.com/vi/OyoscaPt_Gk/hqdefault.jpg" alt="" loading="lazy"><span class="trailer-play" aria-hidden="true"></span></button><noscript><iframe src="https://www.youtube-nocookie.com/embed/OyoscaPt_Gk?playsinline=1&amp;rel=0" title="Maestra Guille, University of Oxford, June 2026" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></noscript></div>
                <figcaption id="ethics-v1-cap"><strong>Maestra Guille (Guillermina Camacho)</strong>, search collective <em>Siguiendo tu Rastro con Amor</em> (“Following Your Trail with Love”). México</figcaption>
              </figure>
              <figure class="bk-video">
                <div class="bk-video-frame"><button type="button" class="trailer-facade" data-yt="H3Xs7lxLQnw" data-title="Yolanda Melo, University of Oxford, June 2026" aria-label="Play: Yolanda Melo, University of Oxford, June 2026"><img src="https://i.ytimg.com/vi/H3Xs7lxLQnw/hqdefault.jpg" alt="" loading="lazy"><span class="trailer-play" aria-hidden="true"></span></button><noscript><iframe src="https://www.youtube-nocookie.com/embed/H3Xs7lxLQnw?playsinline=1&amp;rel=0" title="Yolanda Melo, University of Oxford, June 2026" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></noscript></div>
                <figcaption id="ethics-v2-cap"><strong>Yolanda Melo</strong>, search collective “Fundación Yovany Quevedo: Lazos de Vida”. Colombia</figcaption>
              </figure>
            </div>
          </details>
          <p class="buscadoras-standard" id="buscadoras-standard">At FOUND, the knowledge of searching mothers is the reference standard against which our technology is measured. No spectral index or AI platform replaces that knowledge.</p>
        </div>
      </section>
    </div>
  </div>
</section>
<section class="copro-section reveal" id="coproduction" aria-label="Coproduction with search groups">
  <div class="copro-inner">
    <h2 class="copro-head" id="copro-eyebrow">Coproduction with search groups</h2>
    <div class="copro-grid">
      <div class="copro-quote">
        <figure class="copro-quote-fig">
        <p class="copro-quote-text" id="copro-quote-text">When families speak, they speak in the present tense. "He is a son." "She is a student." The verb stays in present tense. There is an ethic in that grammar.</p>
        <figcaption class="copro-quote-attr" id="copro-quote-attr">A principle FOUND adopted from searching families
        </figcaption>
        </figure>
        <p class="copro-ethics" id="copro-ethics"><em class="copro-ethics-lead">Co-production.</em> Ethics should not be understood as an external constraint imposed on technology. Rather, ethics must be understood as a relational practice that emerges through the search itself.</p>
        <details class="copro-ex">
          <summary class="copro-ex-sum">
            <span class="copro-ex-heads">
              <span class="copro-example-label" id="copro-ex-label">Coproduction in practice &middot; Tlajomulco</span>
              <span class="copro-example-title" id="copro-ex-title">An example of how families codesigned an experimental site</span>
            </span>
            <span class="copro-ex-chev" aria-hidden="true"></span>
          </summary>
          <p class="copro-example-text" id="copro-ex-text">Our experimental sites were not built from institutional data or scientific evidence alone. Families described that when large amounts of soil are moved to install <strong>electrical-tower bases</strong>, clandestine graves can appear in that disturbed ground. So we built one of our sites beside electrical towers to replicate exactly that condition &mdash; and to test how each instrument behaves where the problem actually occurs. The methods adapt to each place; the principle of coproduction with families does not.</p>
        </details>
      </div>
    </div>
    <div class="fwos">
      <h3 class="fwos-title" id="fwos-title">Four ways of seeing the territory</h3>
      <figure class="fwos-figure" aria-label="Diagram: four ways of seeing converging on coproduced search">
        <svg viewBox="0 46 980 428" role="img" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <radialGradient id="fwosCore" cx="50%" cy="50%" r="60%">
              <stop offset="0%" stop-color="#2d5f4d"/>
              <stop offset="100%" stop-color="#0e2a1f"/>
            </radialGradient>
            <linearGradient id="fwosLine" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0%" stop-color="#4a8c73" stop-opacity="0.15"/>
              <stop offset="100%" stop-color="#d4af37" stop-opacity="0.75"/>
            </linearGradient>
            <filter id="fwosShadow" x="-30%" y="-30%" width="160%" height="160%">
              <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#0f172a" flood-opacity="0.14"/>
            </filter>
          </defs>
          <g class="fwos-links" stroke="url(#fwosLine)" stroke-width="2.5" fill="none">
            <line x1="200" y1="120" x2="490" y2="260"/>
            <line x1="780" y1="120" x2="490" y2="260"/>
            <line x1="200" y1="400" x2="490" y2="260"/>
            <line x1="780" y1="400" x2="490" y2="260"/>
          </g>
          <g class="fwos-sparks">
            <circle r="4" fill="#d4af37"><animateMotion dur="3.2s" begin="0s" repeatCount="indefinite" path="M200,120 L490,260"/></circle>
            <circle r="4" fill="#d4af37"><animateMotion dur="3.2s" begin="0.8s" repeatCount="indefinite" path="M780,120 L490,260"/></circle>
            <circle r="4" fill="#d4af37"><animateMotion dur="3.2s" begin="1.6s" repeatCount="indefinite" path="M200,400 L490,260"/></circle>
            <circle r="4" fill="#d4af37"><animateMotion dur="3.2s" begin="2.4s" repeatCount="indefinite" path="M780,400 L490,260"/></circle>
          </g>
          <g class="fwos-node fwos-node-1">
          <g filter="url(#fwosShadow)"><rect x="20" y="70" width="366" height="100" rx="18" fill="#ffffff" stroke="rgba(45,95,77,.16)"/></g>
          <circle class="fwos-dot" cx="62" cy="96" r="6" fill="#d4af37"/>
          <text id="fwos-n1-k" x="80" y="100" font-family="'JetBrains Mono',monospace" font-size="12" font-weight="700" fill="#2d5f4d" letter-spacing=".8">01 &#183; FAMILIES' KNOWLEDGE</text>
          <text id="fwos-n1-t" x="52" y="132" font-family="'DM Sans',sans-serif" font-size="15.5" font-weight="700" fill="#1e4034">Reading the landscape</text>
          <text id="fwos-n1-s" x="52" y="153" font-family="'DM Sans',sans-serif" font-size="13.5" fill="#3f3f3f">Signs in nature &#183; care &#183; memory</text>
          </g>
          <g class="fwos-node fwos-node-2">
          <g filter="url(#fwosShadow)"><rect x="594" y="70" width="366" height="100" rx="18" fill="#ffffff" stroke="rgba(45,95,77,.16)"/></g>
          <circle class="fwos-dot" cx="642" cy="96" r="6" fill="#d4af37"/>
          <text id="fwos-n2-k" x="660" y="100" font-family="'JetBrains Mono',monospace" font-size="12" font-weight="700" fill="#2d5f4d" letter-spacing=".8">02 &#183; CONTEXT ANALYSIS</text>
          <text id="fwos-n2-t" x="632" y="132" font-family="'DM Sans',sans-serif" font-size="15.5" font-weight="700" fill="#1e4034">Territorial &amp; criminal patterns</text>
          <text id="fwos-n2-s" x="632" y="153" font-family="'DM Sans',sans-serif" font-size="13.5" fill="#3f3f3f">Why a place becomes clandestine</text>
          </g>
          <g class="fwos-node fwos-node-3">
          <g filter="url(#fwosShadow)"><rect x="20" y="350" width="366" height="100" rx="18" fill="#ffffff" stroke="rgba(45,95,77,.16)"/></g>
          <circle class="fwos-dot" cx="62" cy="376" r="6" fill="#d4af37"/>
          <text id="fwos-n3-k" x="80" y="380" font-family="'JetBrains Mono',monospace" font-size="12" font-weight="700" fill="#2d5f4d" letter-spacing=".8">03 &#183; REMOTE SENSING &amp; GEOPHYSICS</text>
          <text id="fwos-n3-t" x="52" y="412" font-family="'DM Sans',sans-serif" font-size="15.5" font-weight="700" fill="#1e4034">Reading from air, space &amp; below</text>
          <text id="fwos-n3-s" x="52" y="433" font-family="'DM Sans',sans-serif" font-size="13.5" fill="#3f3f3f">Spectral &#183; LiDAR &#183; seismic &#183; resistivity</text>
          </g>
          <g class="fwos-node fwos-node-4">
          <g filter="url(#fwosShadow)"><rect x="594" y="350" width="366" height="100" rx="18" fill="#ffffff" stroke="rgba(45,95,77,.16)"/></g>
          <circle class="fwos-dot" cx="642" cy="376" r="6" fill="#d4af37"/>
          <text id="fwos-n4-k" x="660" y="380" font-family="'JetBrains Mono',monospace" font-size="12" font-weight="700" fill="#2d5f4d" letter-spacing=".8">04 &#183; MACHINE-LEARNING</text>
          <text id="fwos-n4-t" x="632" y="412" font-family="'DM Sans',sans-serif" font-size="15.5" font-weight="700" fill="#1e4034">Platform-assisted searches</text>
          <text id="fwos-n4-s" x="632" y="433" font-family="'DM Sans',sans-serif" font-size="13.5" fill="#3f3f3f">Models that learn from every site</text>
          </g>
          <circle class="fwos-pulse" cx="490" cy="260" r="92" fill="none" stroke="#d4af37" stroke-width="2"/>
          <circle cx="490" cy="260" r="92" fill="url(#fwosCore)" filter="url(#fwosShadow)"/>
          <circle cx="490" cy="260" r="92" fill="none" stroke="#d4af37" stroke-opacity="0.5" stroke-width="1.5"/>
          <text id="fwos-core1" x="490" y="246" text-anchor="middle" font-family="'DM Serif Display',serif" font-style="italic" font-size="21" fill="#ffffff">Coproduced</text>
          <text id="fwos-core2" x="490" y="272" text-anchor="middle" font-family="'DM Serif Display',serif" font-style="italic" font-size="21" fill="#ffffff">search</text>
          <text id="fwos-sub1" x="490" y="293" text-anchor="middle" font-family="'JetBrains Mono',monospace" font-size="9" fill="rgba(212,175,55,.9)" letter-spacing="1">PRACTICES &#183; PLATFORMS</text>
          <text id="fwos-sub2" x="490" y="306" text-anchor="middle" font-family="'JetBrains Mono',monospace" font-size="9" fill="rgba(212,175,55,.9)" letter-spacing="1">&#183; POLICY</text>
        </svg>
      </figure>
      <ul class="fwos-cards">
        <li class="fwos-card"><span class="fwos-card-k" id="fwosm-n1-k"></span><span class="fwos-card-t" id="fwosm-n1-t"></span><span class="fwos-card-s" id="fwosm-n1-s"></span></li>
        <li class="fwos-card"><span class="fwos-card-k" id="fwosm-n2-k"></span><span class="fwos-card-t" id="fwosm-n2-t"></span><span class="fwos-card-s" id="fwosm-n2-s"></span></li>
        <li class="fwos-card"><span class="fwos-card-k" id="fwosm-n3-k"></span><span class="fwos-card-t" id="fwosm-n3-t"></span><span class="fwos-card-s" id="fwosm-n3-s"></span></li>
        <li class="fwos-card"><span class="fwos-card-k" id="fwosm-n4-k"></span><span class="fwos-card-t" id="fwosm-n4-t"></span><span class="fwos-card-s" id="fwosm-n4-s"></span></li>
        <li class="fwos-card fwos-card-core"><span class="fwos-card-t" id="fwosm-core"></span><span class="fwos-card-s" id="fwosm-coresub"></span></li>
      </ul>
    </div>
  </div>
</section>
<!-- INSTITUTIONAL PARTNERSHIPS -->
<section class="content-section" id="collaborations">
  <div class="section-container">
    <h2 id="collab-title" class="reveal">Institutional Partnerships</h2>
    <div class="collab-wrap reveal" aria-label="Institutional partnerships logos">
      <div class="collab-grid">
        <div class="collab-card collab-card-gif touch-zoomable"><div class="collab-logo"><video poster="/images/mothers_walking.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Search Collectives"><source src="/images/mothers_walking.webm" type="video/webm"><source src="/images/mothers_walking.mp4" type="video/mp4"></video></div><div class="collab-meta"><div class="collab-name" id="collab-item-7">Search Collectives</div><div class="collab-note" id="collab-note-7">Leadership, field expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:47px" src="/images/1%20Executive%20Office%20of%20the%20UN%20Secretary-General.svg" alt="Executive Office of the UN Secretary-General" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-1">Executive Office of the UN Secretary-General</div><div class="collab-note" id="collab-note-1">International collaboration</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:49px" src="/images/logos/partners/fcdo.png" alt="UK FCDO" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-2">UK Foreign, Commonwealth &amp; Development Office (FCDO)</div><div class="collab-note" id="collab-note-2">Policy, Funding, Partnerships</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:44px" src="/images/2%20logo_centrogeo_wide.svg" alt="CentroGeo" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-3">CentroGeo</div><div class="collab-note" id="collab-note-3">Co-lead, Technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:68px" src="/images/580141488dfc53bfdbde59fa6b043438.jpg" alt="University of Guadalajara" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-4">University of Guadalajara (UdeG)</div><div class="collab-note" id="collab-note-4">Technical expertise, Experimental sites</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:39px" src="/images/12%20logo%20ubpd_color_logo.svg" alt="Colombian Search Unit" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-5">Colombian Search Unit (UBPD)</div><div class="collab-note" id="collab-note-5">Casework, Technical exchange</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:48px" src="/images/logos/partners/cnb.png" alt="Mexico National Search Commission" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-6">Mexico's National Search Commission</div><div class="collab-note" id="collab-note-6">National coordination</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:68px" src="/images/logos/partners/british-embassy.png" alt="British Embassy Mexico City" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-8">British Embassy in Mexico City</div><div class="collab-note" id="collab-note-8">Funding, Coordination support</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:58px" src="/images/logos/partners/oxford-festival.png" alt="Oxford Festival of the Arts" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-9">Oxford Festival of the Arts</div><div class="collab-note" id="collab-note-9">Oxford Forum partner</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:42px" src="/images/Beth.jpg" alt="University of Bath" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-10">University of Bath</div><div class="collab-note" id="collab-note-10">Technical expertise, Oxford Forum partner</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:66px" src="/images/logos/partners/bafa.png" alt="BAFA" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-bafa">British Association for Forensic Anthropology</div><div class="collab-note" id="collab-note-bafa">Forensic expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:40px" src="/images/logos/partners/comision-jalisco.png" alt="Comisión de Búsqueda de Jalisco" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-jalisco">Comisión de Búsqueda de Jalisco</div><div class="collab-note" id="collab-note-jalisco">Technical expertise, Coordination</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:68px" src="/images/4%20logo%20oxford-university-logo.png" alt="University of Oxford" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-oxford">University of Oxford</div><div class="collab-note" id="collab-note-oxford">Co-lead, Technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:30px" src="/images/5%20Logotipo_SECIHTI_2025-2030.svg" alt="SECIHTI" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-secihti">Mexico's Science and Technology Secretariat</div><div class="collab-note" id="collab-note-secihti">Funding, Policy impact</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img src="/images/logos/partners/geofisica-unam.png" alt="UNAM Geophysics" loading="lazy" onload="this.classList.remove('loading')" style="--h:46px;filter:brightness(0) invert(0);"></div><div class="collab-meta"><div class="collab-name" id="collab-item-unam-geo">UNAM &ndash; Geophysics</div><div class="collab-note" id="collab-note-unam-geo">Technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:42px" src="/images/logos/partners/ingenieria-unam.png" alt="UNAM Engineering" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-unam-eng">UNAM &ndash; Engineering</div><div class="collab-note" id="collab-note-unam-eng">Technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:50px" src="/images/10%20logo%20FT%2Blogo_Primary%2Bversion_white%2Btext.png" alt="Frontier Tech Hub" loading="lazy" class="collab-img fth"></div><div class="collab-meta"><div class="collab-name" id="collab-item-fth">Frontier Tech Hub</div><div class="collab-note" id="collab-note-fth">Funding, Technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:40px" src="/images/logos/partners/dt-global.png" alt="DT Global" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-dtg">DT Global</div><div class="collab-note" id="collab-note-dtg">Funding, Technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:68px" src="/images/8%20logo%20UPZMG2.png" alt="UPZMG" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-upzmg">UPZMG</div><div class="collab-note" id="collab-note-upzmg">Experimental site</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:68px" src="/images/9%20logo%20UWE%20Bristol.svg" alt="UWE Bristol" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-uwe">UWE Bristol</div><div class="collab-note" id="collab-note-uwe">Funding, Technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:29px" src="/images/dark-non-retina-labco.png" alt="LABCO" loading="lazy" class="collab-img labco"></div><div class="collab-meta"><div class="collab-name" id="collab-item-labco">LABCO</div><div class="collab-note" id="collab-note-labco">Exploring AI together to locate and identify</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:45px" src="/images/logo_eaaf_rd.png" alt="EAAF" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-eaaf">Argentine Forensic Anthropology Team (EAAF)</div><div class="collab-note" id="collab-note-eaaf">Luis Fondebrider, FOUND's advisor</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:68px" src="/images/logos/partners/ori.png" alt="Oxford Robotics Institute" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-ori">Oxford Robotics Institute</div><div class="collab-note" id="collab-note-ori">Partnership, technical expertise</div></div></div>
        <div class="collab-card touch-zoomable"><div class="collab-logo"><img style="--h:68px" src="/images/logo-ipn-guinda.svg" alt="IPN" loading="lazy" class="loading" onload="this.classList.remove('loading')"></div><div class="collab-meta"><div class="collab-name" id="collab-item-ipn">Instituto Politécnico Nacional</div><div class="collab-note" id="collab-note-ipn">Technical expertise, Technology</div></div></div>
      </div>
    </div>
  </div>
</section>
<!-- FOOTER -->
<footer class="footer">
  <div class="footer-content">
    <em id="footer-text">FOUND: Interpreting Nature to Locate Those Who We Are Missing.</em>
    <hr class="footer-line" />
    <figure class="footer-figure reveal touch-zoomable">
      <img src="/images/in-the-flowers-web.jpg" alt="A woman standing in a field of marigolds and roses, holding a close embrace with a figure made entirely of flowers" loading="lazy" decoding="async" class="loading" onload="this.classList.remove('loading')" onerror="this.onerror=null;this.src='https://raw.githubusercontent.com/FOUND-project/found-project.github.io/dd7511b6f55996f5326948a347665c5b24da86ca/images/In%20the%20flowers1.png';this.classList.remove('loading')">
    </figure>
  </div>
</footer>
<script>
{% raw %}
(function(){
  var translations={
    en:{'gif-cap-tag':'Platforms <span class="gif-cap-impl"><span class="gif-caption-brace">{</span>implementor: CentroGeo<span class="gif-caption-brace">}</span></span>','gif-cap-1':'<strong>Spectral indices</strong> &mdash; Identifying substances linked to disappearances via satellite and drone imagery, and when they were present.','gif-cap-2':'<strong>Clandestine sites location</strong> &mdash; AI that finds what was meant to stay hidden.','copro-eyebrow':'Coproduction with search groups','copro-lead':'The knowledge was already there.','copro-more':'Read more','copro-body':'For years, searching mothers have walked hills, ranches, abandoned houses and countless roads across Mexico. They learned to read the earth with a precision no book or scientist taught them: that disturbed soil looks different, that certain flowers bloom where or when they shouldn\'t, that vegetation changes colour where the ground holds extra nutrients as a result of the presence of buried bodies. This is, in effect, forensic knowledge; a practice of citizen science. FOUND begins by listening, learning, and building the place where this knowledge can sit at the same table as science, context analysis, and the institutions responsible for the search.','copro-quote-text':'When families speak, they speak in the present tense. "He is a son." "She is a student." The verb stays in present tense. There is an ethic in that grammar.','copro-quote-attr':'A principle FOUND adopted from searching families','copro-ethics':'<em class="copro-ethics-lead">Co-production.</em> Ethics should not be understood as an external constraint imposed on technology. Rather, ethics must be understood as a relational practice that emerges through the search itself.','copro-ex-label':'Coproduction in practice · Tlajomulco','copro-ex-title':'An example of how families codesigned an experimental site','copro-ex-text':'Our experimental sites were not built from institutional data or scientific evidence alone. Families described that when large amounts of soil are moved to install <strong>electrical-tower bases</strong>, clandestine graves can appear in that disturbed ground. So we built one of our sites beside electrical towers to replicate exactly that condition — and to test how each instrument behaves where the problem actually occurs. The methods adapt to each place; the principle of coproduction with families does not.','fwos-title':'Four ways of seeing the territory','fwos-n1-k':'01 · FAMILIES\' KNOWLEDGE','fwos-n1-t':'Reading the landscape','fwos-n1-s':'Signs in nature · care · memory','fwos-n2-k':'02 · CONTEXT ANALYSIS','fwos-n2-t':'Territorial & criminal patterns','fwos-n2-s':'Why a place becomes clandestine','fwos-n3-k':'03 · REMOTE SENSING & GEOPHYSICS','fwos-n3-t':'Reading from air, space & below','fwos-n3-s':'Spectral · LiDAR · seismic · resistivity','fwos-n4-k':'04 · MACHINE-LEARNING','fwos-n4-t':'Platform-assisted searches','fwos-n4-s':'Models that learn from every site','fwos-core1':'Coproduced','fwos-core2':'search','fwos-sub1':'PRACTICES · PLATFORMS','fwos-sub2':'· POLICY','trailer-eyebrow':'Documentary','trailer-title':'Watch the Trailer','trailer-subtitle':'The story of families, science, and the search for those who are missing.','trailer-caption-text':'FOUND Documentary','collab-item-labco':'LABCO','collab-note-labco':'Exploring AI together to locate and identify','collab-item-eaaf':'Argentine Forensic Anthropology Team (EAAF)','collab-note-eaaf':"Luis Fondebrider, FOUND's advisor",'collab-item-ori':'Oxford Robotics Institute','collab-note-ori':'Partnership, technical expertise','collab-item-ipn':'Instituto Politécnico Nacional','collab-note-ipn':'Technical expertise, Technology','project-subtitle':'<span class="title-accent">Interpreting Nature</span> to Locate Those Who We Are Missing','hero-tagline-static':'Using technology to','word-1':'search.','word-2':'remember.','word-3':'dignify.','word-4':'find.','word-5':'bring closure.','hero-main-text':'Over 130,000 people are registered as disappeared in Mexico. Each one has a name, a story and a family searching for them. <strong>FOUND</strong> is a humanitarian programme that brings frontier technology together with the knowledge of search groups to drive systemic change and improve how governments respond.','featured3-eyebrow':'Featured · New books','featured3-title':'Volumes 2 and 3 of <em>Interpreting Nature to Locate Those We Are Missing</em> are out','featured3-meta':'Free to read and download · 13 December 2026','featured3-link':'Read more <span aria-hidden="true">&#x2192;</span>','featured-pub-eyebrow':'Featured · Radio interview','featured-pub-title':'Indira Navarro and Miguel Moctezuma speak to BBC Newshour about FOUND','featured-pub-meta':'The Story of the Missing and an AI-assisted finding · BBC World Service · 13 December 2026','featured-pub-link':'Read more <span aria-hidden="true">&#x2192;</span>','featured2-eyebrow':'Featured · Field search','featured2-title':'Our machine learning platform contributes to finding two persons in Jalisco, Mexico','featured2-meta':'It works alongside a territorial aptitude model · 22 July 2026','featured2-link':'Read more <span aria-hidden="true">&#x2192;</span>','hero-cue':'The Role of Buscadoras <span class="cue-arrow" aria-hidden="true">&#x2193;</span>','hh-featured-label':'<span class="fxb fxb-hero">{</span>Highlights<span class="fxb fxb-hero">}</span>','tl-eyebrow':'Our journey · 2023 – 2027','tl-sub':'From the first experimental site in Jalisco to platforms now running inside the national search commissions of Mexico and Colombia.','tl-hint-m':'Tap a year to open its milestones','collab-title':'Institutional Partnerships','tech-title':'FOUND<span class="fxb">{</span>in Action<span class="fxb">}</span>','gallery-hint':'Tap to enlarge','tech-group-1':'From air and space','tech-group-2':'On and under the ground','tech-group-3':'Analysis and exchange','tech-item-1':'Multispectral & Hyperspectral Imaging','tech-item-2':'Airborne LiDAR','tech-item-3':'Seismic Noise Interferometry (TIRSA)','tech-item-4':'Electrical Resistivity Tomography, Conductivimetry','tech-item-5':'Satellite Spectral Analysis','tech-item-ml':'Machine Learning','tech-item-6':'Forensic Entomology, Botany, Territorial Analysis, Soil Science','tech-item-kx':'Knowledge Exchanges with local search collectives and authorities',"ethics-sum":"Ethics in their own words (videos)","ethics-sub":"Care as a research topic, a methodology and a practice, and what makes an encounter with a searching family feel like care rather than extraction.","ethics-intro":"These videos were part of a keynote at the Schwarzman Centre for the Humanities, University of Oxford, at the invitation of FOUND and the Oxford Latin American Graduate Network. June 2026.","ethics-v1-cap":"<strong>Maestra Guille (Guillermina Camacho)</strong>, search collective <em>Siguiendo tu Rastro con Amor</em> (“Following Your Trail with Love”). México","ethics-v2-cap":"<strong>Yolanda Melo</strong>, search collective “Fundación Yovany Quevedo: Lazos de Vida”. Colombia","buscadoras-standard":"At FOUND, the knowledge of searching mothers is the reference standard against which our technology is measured. No spectral index or AI platform replaces that knowledge.",'buscadoras-title':'The Role of Buscadoras','buscadoras-text':"Women-led collectives are at the heart of FOUND's work. They have reshaped the national conversation on disappearance and justice. Their search practices, born from lived experience, are vital forensic knowledge. Alongside them, FOUND listens, learns, and incorporates their methods into our technological efforts.",'footer-text':'FOUND: Interpreting Nature to Locate Those Who We Are Missing.','stat-label-1':'Technologies deployed','stat-label-2':'Institutional partners','stat-label-3':'Countries','stat-label-4':'Experimental sites'},
    es:{'gif-cap-tag':'Plataformas <span class="gif-cap-impl"><span class="gif-caption-brace">{</span>implementador: CentroGeo<span class="gif-caption-brace">}</span></span>','gif-cap-1':'<strong>Índices espectrales</strong> &mdash; Identificación de sustancias vinculadas a desapariciones mediante imágenes satelitales y de dron, y de cuándo estuvieron presentes.','gif-cap-2':'<strong>Localización de sitios clandestinos</strong> &mdash; IA que encuentra lo que se quiso mantener oculto.','copro-eyebrow':'Coproducción con colectivos de búsqueda','copro-lead':'El conocimiento ya estaba ahí.','copro-more':'Leer más','copro-body':'Durante años, las madres buscadoras han recorrido cerros, ranchos, casas abandonadas e innumerables caminos y veredas por todo México. Aprendieron a leer la naturaleza con una precisión que ningún libro ni científico les enseñó: que un suelo removido se ve distinto, que ciertas flores brotan donde o cuando no deberían, que la vegetación cambia de color donde el suelo guarda nutrientes adicionales por la presencia de cuerpos enterrados. Esto es, en efecto, un saber forense; una práctica de ciencia ciudadana. FOUND comienza por escuchar, aprender y construir el lugar donde ese conocimiento puede sentarse a la misma mesa que la ciencia, el análisis de contexto y las instituciones responsables de la búsqueda.','copro-quote-text':'Las familias hablan en presente. «Es hijo.» «Es estudiante.» El verbo se mantiene en presente. Hay una ética en esa gramática.','copro-quote-attr':'Un principio que FOUND adoptó de las familias buscadoras','copro-ethics':'<em class="copro-ethics-lead">Coproducción.</em> La ética no debe entenderse como una restricción externa impuesta a la tecnología. Más bien, debe entenderse como una práctica relacional que surge en la búsqueda misma.','copro-ex-label':'Coproducción en la práctica · Tlajomulco','copro-ex-title':'Un ejemplo de cómo las familias codiseñaron un sitio de experimentación','copro-ex-text':'Nuestros sitios de experimentación no se construyeron únicamente a partir de datos institucionales o evidencia científica. Las familias describieron que, cuando se mueven grandes cantidades de tierra para instalar las bases de <strong>torres eléctricas</strong>, pueden aparecer fosas clandestinas en ese suelo removido. Por eso construimos uno de nuestros sitios junto a torres eléctricas para replicar exactamente esa condición — y probar cómo se comporta cada instrumento ahí donde el problema realmente ocurre. Los métodos se adaptan a cada lugar; el principio de coproducción con las familias, no.','fwos-title':'Cuatro maneras de observar el entorno','fwos-n1-k':'01 · CONOCIMIENTO DE LAS FAMILIAS','fwos-n1-t':'Leer el paisaje','fwos-n1-s':'Señales en la naturaleza · cuidado · memoria','fwos-n2-k':'02 · ANÁLISIS DE CONTEXTO','fwos-n2-t':'Patrones territoriales y criminales','fwos-n2-s':'Por qué un lugar se vuelve clandestino','fwos-n3-k':'03 · PERCEPCIÓN REMOTA Y GEOFÍSICA','fwos-n3-t':'Leer desde el aire, el espacio y el subsuelo','fwos-n3-s':'Espectral · LiDAR · sísmico · resistividad','fwos-n4-k':'04 · MACHINE LEARNING','fwos-n4-t':'Búsquedas asistidas por plataformas','fwos-n4-s':'Modelos que aprenden de cada sitio','fwos-core1':'Búsqueda','fwos-core2':'coproducida','fwos-sub1':'PRÁCTICAS · PLATAFORMAS','fwos-sub2':'· POLÍTICAS','trailer-eyebrow':'Documental','trailer-title':'Mira el tráiler','trailer-subtitle':'La historia de las familias, la ciencia y la búsqueda de quienes nos faltan.','trailer-caption-text':'Documental FOUND','collab-item-labco':'LABCO','collab-note-labco':'Explorando juntos el uso de IA para localizar e identificar','collab-item-eaaf':'Equipo Argentino de Antropología Forense (EAAF)','collab-note-eaaf':'Luis Fondebrider, asesor de FOUND','collab-item-ori':'Oxford Robotics Institute','collab-note-ori':'Alianza, experiencia técnica','collab-item-ipn':'Instituto Politécnico Nacional','collab-note-ipn':'Experiencia técnica, desarrollo tecnológico','project-subtitle':'<span class="title-accent">Interpretar la Naturaleza</span> para Encontrar a Quienes Nos Faltan','hero-tagline-static':'Usando tecnología para','word-1':'buscar.','word-2':'recordar.','word-3':'dignificar.','word-4':'encontrar.','word-5':'dar cierre.','hero-main-text':'Más de 130,000 personas están registradas como desaparecidas en México. Cada una tiene un nombre, una historia y una familia que la busca. <strong>FOUND</strong> es un programa humanitario que une tecnología de frontera con el conocimiento de los colectivos de búsqueda para impulsar cambios sistémicos y mejorar la respuesta de los gobiernos.','featured3-eyebrow':'Destacado · Nuevos libros','featured3-title':'Ya están disponibles los volúmenes 2 y 3 de <em>Interpretar la naturaleza para encontrar a quienes nos faltan</em>','featured3-meta':'Lectura y descarga gratuitas · 13 de diciembre de 2026','featured3-link':'Leer más <span aria-hidden="true">&#x2192;</span>','featured-pub-eyebrow':'Destacado · Entrevista de radio','featured-pub-title':'Indira Navarro y Miguel Moctezuma hablan de FOUND en BBC Newshour','featured-pub-meta':'The Story of the Missing y un hallazgo con ayuda de IA · BBC World Service · 13 de diciembre de 2026','featured-pub-link':'Leer más <span aria-hidden="true">&#x2192;</span>','featured2-eyebrow':'Destacado · Búsqueda en campo','featured2-title':'Nuestra plataforma de aprendizaje automático contribuye a encontrar a dos personas en Jalisco, México','featured2-meta':'Funciona a la par de un modelo de aptitud territorial · 22 de julio de 2026','featured2-link':'Leer más <span aria-hidden="true">&#x2192;</span>','hero-cue':'El papel de las buscadoras <span class="cue-arrow" aria-hidden="true">&#x2193;</span>','hh-featured-label':'<span class="fxb fxb-hero">{</span>Relevante<span class="fxb fxb-hero">}</span>','tl-eyebrow':'Nuestro camino · 2023 – 2027','tl-sub':'Del primer sitio experimental en Jalisco a plataformas que hoy operan dentro de las comisiones nacionales de México y Colombia.','tl-hint-m':'Toca un año para ver sus hitos','collab-title':'Alianzas institucionales','tech-title':'FOUND<span class="fxb">{</span>en acción<span class="fxb">}</span>','gallery-hint':'Toca para ampliar','tech-group-1':'Desde el aire y el espacio','tech-group-2':'En el terreno y el subsuelo','tech-group-3':'Análisis e intercambio','tech-item-1':'Imágenes multiespectrales e hiperespectrales','tech-item-2':'LiDAR aerotransportado','tech-item-3':'Interferometría de ruido sísmico (TIRSA)','tech-item-4':'Tomografía de resistividad eléctrica y mediciones de conductividad','tech-item-5':'Análisis espectral satelital','tech-item-ml':'Machine Learning','tech-item-6':'Entomología forense, botánica, análisis territorial y ciencia del suelo','tech-item-kx':'Intercambios de conocimiento con colectivos de búsqueda locales y autoridades',"ethics-sum":"Ética en sus propias palabras (videos)","ethics-sub":"El cuidado como tema de investigación, como metodología y como práctica, y qué hace que un encuentro con una familia buscadora se sienta como cuidado y no como extracción.","ethics-intro":"Estos videos formaron parte de una conferencia magistral en el Schwarzman Centre for the Humanities, Universidad de Oxford, por invitación de FOUND y de la Oxford Latin American Graduate Network. Junio de 2026.","ethics-v1-cap":"<strong>Maestra Guille (Guillermina Camacho)</strong>, colectivo de búsqueda <em>Siguiendo tu Rastro con Amor</em>. México","ethics-v2-cap":"<strong>Yolanda Melo</strong>, colectivo de búsqueda “Fundación Yovany Quevedo: Lazos de Vida”. Colombia","buscadoras-standard":"En FOUND, el conocimiento de las madres buscadoras es el estándar de referencia con el que se mide nuestra tecnología. Ningún índice espectral ni plataforma de IA reemplaza ese conocimiento.",'buscadoras-title':'El papel de las buscadoras','buscadoras-text':'Los colectivos liderados por mujeres están en el corazón del trabajo de FOUND. Han transformado la conversación nacional sobre desaparición y justicia. Sus prácticas de búsqueda, nacidas de la experiencia vivida, constituyen un saber forense fundamental. FOUND escucha, aprende e incorpora sus métodos en nuestros esfuerzos tecnológicos.','footer-text':'FOUND: Interpretar la Naturaleza para Encontrar a Quienes Nos Faltan.','stat-label-1':'Tecnologías desplegadas','stat-label-2':'Socios institucionales','stat-label-3':'Países','stat-label-4':'Sitios de experimentación'}
  };
  /* ---------- TIMELINE DATA ---------- */
  var TL_KIND={
    field:['Field','Campo'],
    tech:['Platform','Plataforma'],
    inst:['Institutional','Institucional'],
    media:['Media','Medios'],
    award:['Recognition','Reconocimiento'],
    research:['Research','Investigación']
  };
  var TL_SOON={en:'Upcoming',es:'Próximamente'};
  var TL_MORE={en:'Read',es:'Leer'};
  var TL=[
    {y:'2023',m:['MAY','MAY'],k:'field',t:['First experimental site, University of Guadalajara','Primer sitio experimental, Universidad de Guadalajara']},
    {y:'2023',m:['AUG','AGO'],k:'field',t:['First studies in forensic entomology, botany, territorial analysis and soil science','Primeros estudios de entomología forense, botánica, análisis territorial y ciencia del suelo']},
    {y:'2024',m:['JAN','ENE'],k:'media',t:['FOUND in Reuters','FOUND en Reuters']},
    {y:'2024',m:['FEB','FEB'],k:'field',t:['First LiDAR at the Forensic Experimentation Sites','Primer LiDAR en los Sitios de Experimentación Forense']},
    {y:'2024',m:['MAR','MAR'],k:'inst',t:['Presented at the British Embassy in Uruguay','Presentación en la Embajada Británica en Uruguay']},
    {y:'2024',m:['MAY','MAY'],k:'inst',t:['Hosted by Ciaran Martin, University of Oxford','Sesión organizada por Ciaran Martin, Universidad de Oxford']},
    {y:'2024',m:['AUG','AGO'],k:'inst',t:['Funding secured from the FCDO’s Frontier Tech Hub','Financiamiento obtenido del Frontier Tech Hub de la FCDO']},
    {y:'2024',m:['NOV','NOV'],k:'research',t:['FOUND in Just Security','FOUND en Just Security']},
    {y:'2024',m:['DEC','DIC'],k:'inst',t:['Keynote at the British Association for Forensic Anthropology','Conferencia magistral en la British Association for Forensic Anthropology']},
    {y:'2024',m:['DEC','DIC'],k:'research',h:'fil-guadalajara-book-launch',t:['FOUND book, Volume 1, presented at the FIL, Guadalajara','Volumen 1 del libro de FOUND presentado en la FIL, Guadalajara']},
    {y:'2025',m:['MAR','MAR'],k:'field',t:['First electromagnetic conductivity (FDEM) studies: 27 findings','Primeros estudios de conductividad electromagnética (FDEM): 27 hallazgos']},
    {y:'2025',m:['MAR','MAR'],k:'field',t:['First seismic noise studies','Primeros estudios de ruido sísmico']},
    {y:'2025',m:['JUN','JUN'],k:'research',h:'oxford-disappearance-of-worlds',t:['‘Disappearance of Worlds’ exhibition, Oxford — with buscadora Indira Navarro in person','Exposición ‘Disappearance of Worlds’, Oxford — con la buscadora Indira Navarro en persona']},
    {y:'2025',m:['JUL','JUL'],k:'media',h:'international-media',t:['FOUND in AP, The Independent, LA Times, VICE and NBC','FOUND en AP, The Independent, LA Times, VICE y NBC']},
    {y:'2025',m:['AUG','AGO'],k:'field',t:['First hyperspectral flight for search purposes','Primer vuelo hiperespectral con fines de búsqueda']},
    {y:'2025',m:['SEP','SEP'],k:'inst',h:'ubpd-first-visit',t:['Colombia Search Unit (UBPD) visits the experimental sites','La Unidad de Búsqueda de Colombia (UBPD) visita los sitios experimentales']},
    {y:'2025',m:['NOV','NOV'],k:'media',h:'guardian-article',t:['FOUND in The Guardian','FOUND en The Guardian']},
    {y:'2025',m:['DEC','DIC'],k:'award',h:'mariela-award',t:['Sir Nicholas Browne Award by the FCDO to FOUND’s pioneer','Premio Sir Nicholas Browne de la FCDO a la pionera de FOUND']},
    {y:'2026',m:['FEB','FEB'],k:'tech',h:'colombia-ubpd-integration',t:['Platform integrated with the Colombia Search Unit (UBPD)','Plataforma integrada con la Unidad de Búsqueda de Colombia (UBPD)']},
    {y:'2026',m:['FEB','FEB'],k:'inst',t:['FOUND invited by Colombia’s Search Unit (UBPD) as observer to the handover of the remains of Camilo Torres','FOUND invitado por la Unidad de Búsqueda de Colombia (UBPD) como observador a la entrega de los restos de Camilo Torres']},
    {y:'2026',m:['MAR','MAR'],k:'inst',h:'cnb-agreement',t:['Agreement signed with the Mexico National Search Commission (CNB)','Convenio firmado con la Comisión Nacional de Búsqueda (CNB) de México']},
    {y:'2026',m:['APR','ABR'],k:'tech',t:['Platform integrated with the Mexico National Search Commission (CNB)','Plataforma integrada con la Comisión Nacional de Búsqueda (CNB)']},
    {y:'2026',m:['JUN','JUN'],k:'inst',h:'found-identia-oxford-event',t:['Public event with identIA, University of Oxford','Evento público con identIA, Universidad de Oxford']},
    {y:'2026',m:['JUN','JUN'],k:'field',t:['Zacatecas: clandestine crematorium located','Zacatecas: crematorio clandestino localizado']},
    {y:'2026',m:['JUL','JUL'],k:'inst',t:['Luis Fondebrider joins as Forensic Advisor','Luis Fondebrider se suma como Asesor Forense']},
    {y:'2026',m:['JUL','JUL'],k:'inst',t:['Indira Navarro and Guillermina Camacho join the Advisory Board','Indira Navarro y Guillermina Camacho se suman al Consejo Asesor']},
    {y:'2026',m:['JUL','JUL'],k:'inst',h:'aiforgood-itu-2026',t:['AI for Good Global Summit, Geneva','Cumbre Global AI for Good, Ginebra']},
    {y:'2026',m:['JUL','JUL'],k:'field',h:'jalisco-ml-finding-2026',t:['Jalisco: recovery of persons located through machine learning','Jalisco: recuperación de personas localizadas mediante machine learning']},
    {y:'2026',m:['AUG','AGO'],k:'award',t:['Invited to the Routledge Handbook on Forensic Anthropology and Human Rights','Invitación al Routledge Handbook on Forensic Anthropology and Human Rights']},
    {y:'2026',m:['NOV','NOV'],k:'inst',h:'when-words-become-search-2026',t:['Colombia’s Search Unit (UBPD) with FOUND at Oxford: screening of ‘Cuando la palabra se hace búsqueda’','La Unidad de Búsqueda de Colombia (UBPD) con FOUND en Oxford: proyección de ‘Cuando la palabra se hace búsqueda’']},
    {y:'2026',m:['DEC','DIC'],k:'research',h:'books-volumes-2-3-2026',t:['FOUND book, Volumes 2 & 3, presented at the FIL','Volúmenes 2 y 3 del libro de FOUND presentados en la FIL']},
    {y:'2026',m:['DEC','DIC'],k:'research',h:'story-of-the-missing-bath-2026',t:['‘The Story of the Missing’ opens: a T-shirt from Jalisco and a teddy bear from Zacatecas join a permanent exhibition in the UK','Abre ‘The Story of the Missing’: una playera de Jalisco y un osito de Zacatecas, en exposición permanente en Reino Unido']},
    {y:'2026',m:['DEC','DIC'],k:'media',h:'bbc-newshour-2026',t:['FOUND on BBC World Service: Indira Navarro and Miguel Moctezuma speak to Newshour','FOUND en BBC World Service: Indira Navarro y Miguel Moctezuma hablan en Newshour']},
    {y:'2027',m:['FEB','FEB'],k:'inst',s:1,t:['State trainings in Colima, Zacatecas and Sonora','Capacitaciones estatales en Colima, Zacatecas y Sonora']},
    {y:'2027',m:['FEB','FEB'],k:'research',s:1,t:['Worldwide premiere of ‘The Pattern Hunters’, by Storyteller Films for CNA','Estreno mundial de ‘The Pattern Hunters’, de Storyteller Films para CNA']}
  ];
  var TL_LEAF='<svg class="tl-leaf" viewBox="0 0 22 26" aria-hidden="true" focusable="false">'
    +'<g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    +'<path d="M11 1C3.9 7.4 3.3 17.4 11 25 18.7 17.4 18.1 7.4 11 1Z"/>'
    +'<path d="M11 3.2V23.4"/>'
    +'<path d="M11 9.6 6.6 13.4M11 16 7.1 19.4"/>'
    +'<path d="M11 8.8h3.5V6.2M11 15.4h4.1V12"/>'
    +'</g><g fill="currentColor">'
    +'<circle cx="14.5" cy="5" r="1.5"/><circle cx="15.1" cy="10.8" r="1.5"/>'
    +'</g></svg>';
  var reduceMotion=false;
  try{reduceMotion=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
  /* ---------- HERO WORD CAROUSEL ---------- */
  var heroWords=[],wordIndex=0,wordInterval=null;
  function buildHeroWords(lang){var dict=translations[lang]||translations.en;heroWords=['word-1','word-2','word-3','word-4','word-5'].map(function(k){return dict[k]}).filter(Boolean);wordIndex=0;var span=document.getElementById('hero-word');if(span&&heroWords.length)span.textContent=heroWords[0]}
  function startWordRotation(){var span=document.getElementById('hero-word');if(wordInterval)clearInterval(wordInterval);if(!span||heroWords.length<2)return;wordInterval=setInterval(function(){span.classList.add('fading-out');setTimeout(function(){wordIndex=(wordIndex+1)%heroWords.length;span.textContent=heroWords[wordIndex];span.classList.remove('fading-out');span.classList.add('fading-in');requestAnimationFrame(function(){requestAnimationFrame(function(){span.classList.remove('fading-in')})})},280)},1800)}
  /* ---------- TIMELINE ---------- */
  var tlVp,tlTrack,tlBar,tlPrev,tlNext,tlObs=null,tlLang='en',tlPlaced=false;
  function tlHorizontal(){return !!tlVp&&(tlVp.scrollWidth-tlVp.clientWidth)>8}
  function tlAccordion(){try{return window.matchMedia&&window.matchMedia('(max-width: 860px)').matches}catch(e){return false}}
  function tlRender(lang){
    tlTrack=document.getElementById('tl-track');tlVp=document.getElementById('tl-viewport');
    if(!tlTrack)return;
    tlLang=lang;
    var i=(lang==='es')?1:0,ratio=0;
    if(tlVp&&tlVp.scrollWidth>tlVp.clientWidth)ratio=tlVp.scrollLeft/(tlVp.scrollWidth-tlVp.clientWidth);
    var openYears={};
    Array.prototype.forEach.call(tlTrack.querySelectorAll('.tl-group.is-open'),function(g){openYears[g.getAttribute('data-year')]=true});
    tlTrack.innerHTML='';
    var counts={};
    TL.forEach(function(it){counts[it.y]=(counts[it.y]||0)+1});
    var lastYear=null,group=null,flip=0;
    TL.forEach(function(it,idx){
      if(it.y!==lastYear){
        var btn=document.createElement('button');
        btn.type='button';btn.className='tl-year';btn.setAttribute('data-year',it.y);
        btn.id='tl-year-'+it.y;
        var pill=document.createElement('span');pill.className='tl-year-pill';
        pill.innerHTML=TL_LEAF+'<span class="tl-year-num"></span><span class="tl-year-count"></span><span class="tl-year-chev" aria-hidden="true"></span>';
        pill.querySelector('.tl-year-num').textContent=it.y;
        pill.querySelector('.tl-year-count').textContent=counts[it.y];
        btn.appendChild(pill);
        tlTrack.appendChild(btn);
        group=document.createElement('div');
        group.className='tl-group'+(openYears[it.y]?' is-open':'');
        group.setAttribute('data-year',it.y);
        group.id='tl-group-'+it.y;
        btn.setAttribute('aria-controls',group.id);
        tlTrack.appendChild(group);
        lastYear=it.y;
      }
      var art=document.createElement('article');
      art.className='tl-item '+((flip%2===0)?'tl-up':'tl-down');
      art.setAttribute('data-year',it.y);
      if(it.s)art.setAttribute('data-soon','1');
      if(!it.h)art.setAttribute('tabindex','0');
      var card=document.createElement('div');card.className='tl-card';
      var meta=document.createElement('div');meta.className='tl-meta';
      var mo=document.createElement('span');mo.className='tl-month';mo.textContent=it.m[i];meta.appendChild(mo);
      var kd=document.createElement('span');kd.className='tl-kind';kd.setAttribute('data-kind',it.k);kd.textContent=(TL_KIND[it.k]||['',''])[i];meta.appendChild(kd);
      if(it.s){var sn=document.createElement('span');sn.className='tl-soon';sn.textContent=TL_SOON[lang]||TL_SOON.en;meta.appendChild(sn)}
      var tx=document.createElement('p');tx.className='tl-text';tx.textContent=it.t[i];
      card.appendChild(meta);card.appendChild(tx);
      if(it.h){
        var more=document.createElement('a'),word=TL_MORE[lang]||TL_MORE.en;
        more.className='tl-link';more.href='/news/#'+it.h;more.draggable=false;more.textContent=word+' \u2192';
        more.setAttribute('aria-label',word+': '+it.t[i]);
        meta.appendChild(more);
      }
      var stem=document.createElement('span');stem.className='tl-stem';
      var dot=document.createElement('span');dot.className='tl-dot';
      art.appendChild(card);art.appendChild(stem);art.appendChild(dot);
      group.appendChild(art);flip++;
    });
    Array.prototype.forEach.call(tlTrack.querySelectorAll('.tl-year'),function(btn){
      btn.addEventListener('click',function(){
        if(tlAccordion())tlToggleYear(btn.getAttribute('data-year'));
        else tlGoToYear(btn.getAttribute('data-year'));
      });
    });
    tlApplyMode();
    tlAnimate();
    if(tlVp&&ratio>0){var max=tlVp.scrollWidth-tlVp.clientWidth;if(max>0)tlVp.scrollLeft=ratio*max}
    tlPlace();
    tlSync();
  }
  /* first time the rail is horizontal, start at the newest end */
  function tlPlace(){if(tlPlaced||!tlHorizontal())return;tlVp.scrollLeft=tlVp.scrollWidth-tlVp.clientWidth;tlPlaced=true}
  function tlApplyMode(){
    if(!tlTrack)return;
    var acc=tlAccordion();
    Array.prototype.forEach.call(tlTrack.querySelectorAll('.tl-year'),function(btn){
      if(acc){
        var g=tlTrack.querySelector('.tl-group[data-year="'+btn.getAttribute('data-year')+'"]');
        btn.setAttribute('aria-expanded',(g&&g.classList.contains('is-open'))?'true':'false');
      }else{
        btn.removeAttribute('aria-expanded');
      }
    });
  }
  function tlToggleYear(year,forceOpen){
    var g=tlTrack.querySelector('.tl-group[data-year="'+year+'"]');
    var btn=tlTrack.querySelector('.tl-year[data-year="'+year+'"]');
    if(!g||!btn)return false;
    var open=forceOpen===true?true:!g.classList.contains('is-open');
    g.classList.toggle('is-open',open);
    btn.setAttribute('aria-expanded',open?'true':'false');
    return open;
  }
  function tlAnimate(){
    if(reduceMotion||!('IntersectionObserver' in window)){tlTrack.classList.remove('tl-anim');return}
    if(tlObs)tlObs.disconnect();
    tlTrack.classList.add('tl-anim');
    tlObs=new IntersectionObserver(function(entries){entries.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');tlObs.unobserve(e.target)}})},{threshold:0.18});
    Array.prototype.forEach.call(tlTrack.querySelectorAll('.tl-item'),function(el){tlObs.observe(el)});
  }
  function tlSync(){
    if(!tlVp||!tlTrack)return;
    var max=tlVp.scrollWidth-tlVp.clientWidth;
    if(tlBar)tlBar.style.width=(max>0?(tlVp.scrollLeft/max)*100:0).toFixed(2)+'%';
    if(tlPrev)tlPrev.disabled=tlVp.scrollLeft<=2;
    if(tlNext)tlNext.disabled=max<=0||tlVp.scrollLeft>=max-2;
    var markers=tlTrack.querySelectorAll('.tl-year'),active=null;
    if(tlHorizontal()){
      if(max>0&&tlVp.scrollLeft>=max-4){active=markers[markers.length-1].getAttribute('data-year')}
      else if(tlVp.scrollLeft<=4){active=markers[0].getAttribute('data-year')}
      else{
        var probe=tlVp.scrollLeft+tlVp.clientWidth*0.3;
        for(var i=0;i<markers.length;i++){if(markers[i].offsetLeft<=probe)active=markers[i].getAttribute('data-year')}
      }
    }else{
      var best=Infinity;
      for(var j=0;j<markers.length;j++){var d=Math.abs(markers[j].getBoundingClientRect().top-120);if(d<best){best=d;active=markers[j].getAttribute('data-year')}}
    }
    if(!active&&markers.length)active=markers[0].getAttribute('data-year');
    Array.prototype.forEach.call(document.querySelectorAll('.tl-chip'),function(c){c.classList.toggle('is-active',c.getAttribute('data-year')===active)});
  }
  function tlGoToYear(year){
    var marker=tlTrack.querySelector('.tl-year[data-year="'+year+'"]');
    if(!marker)return;
    if(tlHorizontal()){
      var left=Math.max(0,marker.offsetLeft-tlVp.clientWidth*0.14);
      if(tlVp.scrollTo)tlVp.scrollTo({left:left,behavior:reduceMotion?'auto':'smooth'});else tlVp.scrollLeft=left;
    }else{
      if(tlAccordion())tlToggleYear(year,true);
      marker.scrollIntoView({behavior:reduceMotion?'auto':'smooth',block:'center'});
    }
  }
  function tlNudge(dir){
    if(!tlHorizontal())return;
    var step=Math.max(240,tlVp.clientWidth*0.78);
    var left=tlVp.scrollLeft+dir*step;
    if(tlVp.scrollTo)tlVp.scrollTo({left:left,behavior:reduceMotion?'auto':'smooth'});else tlVp.scrollLeft=left;
  }
  function setupTimeline(){
    tlVp=document.getElementById('tl-viewport');tlTrack=document.getElementById('tl-track');
    tlBar=document.getElementById('tl-bar');tlPrev=document.getElementById('tl-prev');tlNext=document.getElementById('tl-next');
    if(!tlVp||!tlTrack)return;
    tlVp.addEventListener('scroll',tlSync,{passive:true});
    window.addEventListener('resize',function(){tlApplyMode();tlPlace();tlSync()});
    window.addEventListener('scroll',function(){if(!tlHorizontal())tlSync()},{passive:true});
    if(tlPrev)tlPrev.addEventListener('click',function(){tlNudge(-1)});
    if(tlNext)tlNext.addEventListener('click',function(){tlNudge(1)});
    Array.prototype.forEach.call(document.querySelectorAll('.tl-chip'),function(chip){
      chip.addEventListener('click',function(){tlGoToYear(chip.getAttribute('data-year'))});
    });
    /* drag to scroll (mouse only; touch keeps native scrolling) */
    var down=false,startX=0,startLeft=0,moved=false;
    tlVp.addEventListener('pointerdown',function(e){
      if(e.pointerType!=='mouse'||e.button!==0||!tlHorizontal())return;
      down=true;moved=false;startX=e.clientX;startLeft=tlVp.scrollLeft;tlVp.classList.add('is-dragging');
    });
    tlVp.addEventListener('pointermove',function(e){
      if(!down)return;
      var dx=e.clientX-startX;
      if(Math.abs(dx)>3)moved=true;
      if(moved){tlVp.scrollLeft=startLeft-dx;e.preventDefault()}
    });
    ['pointerup','pointercancel','pointerleave'].forEach(function(ev){
      tlVp.addEventListener(ev,function(){down=false;tlVp.classList.remove('is-dragging')});
    });
    tlVp.addEventListener('click',function(e){if(moved&&e.detail!==0){e.preventDefault();e.stopPropagation();moved=false}},true);
  }
  /* ---------- STAT COUNTERS ---------- */
  function setupCounters(){
    var vals=document.querySelectorAll('.stat-value');
    if(!vals.length)return;
    if(reduceMotion||!('IntersectionObserver' in window))return;
    var obs=new IntersectionObserver(function(entries){
      entries.forEach(function(entry){
        if(!entry.isIntersecting)return;
        var el=entry.target,target=parseInt(el.getAttribute('data-to'),10)||0,start=null,dur=1100;
        obs.unobserve(el);
        function step(ts){
          if(start===null)start=ts;
          var p=Math.min((ts-start)/dur,1);
          el.textContent=Math.round(target*(1-Math.pow(1-p,3)));
          if(p<1)requestAnimationFrame(step);
        }
        el.textContent='0';
        requestAnimationFrame(step);
      });
    },{threshold:0.4});
    Array.prototype.forEach.call(vals,function(el){obs.observe(el)});
  }
  /* ---------- LANGUAGE ---------- */
  function setLanguage(lang){
    var dict=translations[lang]||translations.en;
    Object.keys(dict).forEach(function(id){var el=document.getElementById(id);if(el)el.innerHTML=dict[id]});
    document.documentElement.setAttribute('lang',lang==='es'?'es':'en');
    Array.prototype.forEach.call(document.querySelectorAll('.lang-btn'),function(btn){btn.classList.toggle('active',btn.dataset.lang===lang)});
    try{localStorage.setItem('found-lang',lang)}catch(e){}
    buildHeroWords(lang);startWordRotation();tlRender(lang);syncFwosCards();
  }
  /* the small-screen card list mirrors the diagram, so it never drifts out of sync */
  function syncFwosCards(){
    [1,2,3,4].forEach(function(i){
      ['k','t','s'].forEach(function(sfx){
        var src=document.getElementById('fwos-n'+i+'-'+sfx),dst=document.getElementById('fwosm-n'+i+'-'+sfx);
        if(src&&dst)dst.textContent=src.textContent;
      });
    });
    var c1=document.getElementById('fwos-core1'),c2=document.getElementById('fwos-core2'),
        s1=document.getElementById('fwos-sub1'),s2=document.getElementById('fwos-sub2'),
        dc=document.getElementById('fwosm-core'),ds=document.getElementById('fwosm-coresub');
    if(dc&&c1&&c2)dc.textContent=(c1.textContent+' '+c2.textContent).trim();
    if(ds&&s1&&s2)ds.textContent=(s1.textContent+' '+s2.textContent).replace(/\s+/g,' ').trim();
  }
  function setupScrollReveal(){var reveals=document.querySelectorAll('.reveal');if(!reveals.length)return;if('IntersectionObserver' in window){var observer=new IntersectionObserver(function(entries){entries.forEach(function(entry){if(entry.isIntersecting)entry.target.classList.add('is-visible')})},{threshold:0.05,rootMargin:'0px 0px -20px 0px'});Array.prototype.forEach.call(reveals,function(el){observer.observe(el)});document.body.classList.add('reveal-ready')}}
  function setupTouchZoom(){
    var zoomables=document.querySelectorAll('.touch-zoomable');if(!zoomables.length)return;
    var mq=window.matchMedia?window.matchMedia('(max-width: 768px)'):null;
    var box=null,startY=0;
    function close(){if(!box)return;box.parentNode.removeChild(box);box=null;document.body.classList.remove('zoom-active')}
    function open(src,alt){
      close();
      box=document.createElement('div');box.className='zoom-lightbox';box.setAttribute('role','dialog');box.setAttribute('aria-label',alt||'Image');
      var im;
      if(src&&src.nodeName==='VIDEO'){im=src.cloneNode(true);im.removeAttribute('class');im.muted=true;im.setAttribute('playsinline','');im.autoplay=true}
      else{im=document.createElement('img');im.src=src;im.alt=alt||''}
      box.appendChild(im);if(im.play)try{im.play()}catch(e){}
      var x=document.createElement('button');x.type='button';x.className='zoom-close';x.setAttribute('aria-label','Close');x.innerHTML='&times;';box.appendChild(x);
      box.addEventListener('click',close);
      box.addEventListener('touchstart',function(e){startY=e.touches[0].clientY},{passive:true});
      box.addEventListener('touchmove',function(e){if(Math.abs(e.touches[0].clientY-startY)>12)close()},{passive:true});
      box.addEventListener('wheel',close,{passive:true});
      document.body.appendChild(box);document.body.classList.add('zoom-active');
    }
    Array.prototype.forEach.call(zoomables,function(el){
      el.addEventListener('click',function(e){
        if(!mq||!mq.matches)return;
        var im=el.querySelector('img'),vd=el.querySelector('video');if(!im&&!vd)return;
        e.preventDefault();e.stopPropagation();
        if(im)open(im.currentSrc||im.src,im.alt);else open(vd,vd.getAttribute('aria-label'));
      });
    });
    window.addEventListener('scroll',close,{passive:true});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
  }
  /* Moving belts: clone the items once so the strip can loop, then drift it
     right-to-left by scrolling. Without JS (or with reduced motion) the strip
     is still an ordinary swipeable row. Pauses on hover, touch and zoom. */
  function setupBelts(){
    var belts=document.querySelectorAll('[data-belt],[data-belt-mobile]');
    Array.prototype.forEach.call(belts,function(belt){
      var items=Array.prototype.slice.call(belt.children);if(items.length<2)return;
      items.forEach(function(it){var c=it.cloneNode(true);c.setAttribute('aria-hidden','true');c.classList.add('belt-clone');var im=c.querySelector('img');if(im){im.classList.remove('loading');im.removeAttribute('onload')}belt.appendChild(c)});
      if(reduceMotion)return;
      var firstClone=belt.querySelector('.belt-clone');
      var mq=belt.hasAttribute('data-belt-mobile')&&window.matchMedia?window.matchMedia('(max-width: 700px)'):null;
      var speed=.04,pos=0,last=0,held=false,visible=true,resumeT=null;
      function loopWidth(){return firstClone.offsetLeft-items[0].offsetLeft}
      function hold(){held=true;clearTimeout(resumeT)}
      function release(delay){clearTimeout(resumeT);resumeT=setTimeout(function(){pos=belt.scrollLeft;held=false},delay)}
      belt.addEventListener('mouseenter',hold);
      belt.addEventListener('mouseleave',function(){release(0)});
      belt.addEventListener('touchstart',hold,{passive:true});
      belt.addEventListener('touchend',function(){release(2500)},{passive:true});
      belt.addEventListener('wheel',function(){hold();release(2500)},{passive:true});
      belt.addEventListener('scroll',function(){var w=loopWidth();if(held&&w>0&&belt.scrollLeft>=w){belt.scrollLeft-=w}},{passive:true});
      if('IntersectionObserver' in window){new IntersectionObserver(function(es){visible=es[0].isIntersecting}).observe(belt)}
      function step(t){
        var dt=last?Math.min(t-last,64):0;last=t;
        if(visible&&!held&&!document.body.classList.contains('zoom-active')&&(!mq||mq.matches)){
          var w=loopWidth();pos+=dt*speed;if(w>0&&pos>=w)pos-=w;belt.scrollLeft=pos;
        }
        window.requestAnimationFrame(step);
      }
      window.requestAnimationFrame(step);
    });
  }
  /* looping clips only play while they are on screen */
  function setupVideos(){
    if(!('IntersectionObserver' in window))return;
    var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){var pr=v.play();if(pr&&pr.catch)pr.catch(function(){})}else{v.pause()}})},{rootMargin:'200px 0px'});
    Array.prototype.forEach.call(document.querySelectorAll('video[autoplay]'),function(v){io.observe(v)});
  }
  function setupTrailer(){
    Array.prototype.forEach.call(document.querySelectorAll('.trailer-facade'),function(btn){
    btn.addEventListener('click',function(){
      var f=document.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+btn.getAttribute('data-yt')+'?autoplay=1&playsinline=1&rel=0&modestbranding=1';
      f.title=btn.getAttribute('data-title')||'FOUND Documentary Trailer';
      f.setAttribute('allow','autoplay; encrypted-media; picture-in-picture; fullscreen');
      f.setAttribute('allowfullscreen','');
      btn.parentNode.replaceChild(f,btn);
    });
    });
  }
  function init(){
    var savedLang=null;try{savedLang=localStorage.getItem('found-lang')}catch(e){}
    var initialLang=(savedLang==='es')?'es':'en';
    setupTimeline();
    setLanguage(initialLang);
    Array.prototype.forEach.call(document.querySelectorAll('.lang-btn'),function(btn){btn.addEventListener('click',function(){setLanguage(btn.dataset.lang)})});
    setupTrailer();setupBelts();setupVideos();setupTouchZoom();setupScrollReveal();setupCounters();
  }
  if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',init)}else{init()}
})();
{% endraw %}
</script>
