# FOUND website — working notes

Jekyll site on GitHub Pages (minimal-mistakes theme, vendored under `_sass/`,
`_includes/`, `_layouts/`). Served at **found-project.org** from `master`.

## Workflow the site owner expects

Take every change all the way to `master` yourself. Do not stop at a pushed
branch and do not wait for the Claude Code UI to open a PR — it does so on a
delay of several minutes, which has repeatedly left work stranded.

1. Commit with a descriptive message
2. Push the working branch
3. **Open the PR yourself** (`create_pull_request`)
4. **Merge it** into `master`

If the UI races you and opens its own PR first, yours fails as a duplicate —
harmless, just merge whichever exists. Stop at step 3 only if the owner asks to
review first.

`master` is the live site: merging deploys it.

**Work on this site in cloud sessions, never in a local copy** (owner, Dec 2026): a local
session once left timeline changes stranded on their computer.

## Tools and safety (Dec 2026)

`tools/found.py` edits photos and videos and checks files before they are published; the
`found-media` skill (`.claude/skills/found-media/SKILL.md`) says which command to use and
the rules for faces and locations. Prefer it to one-off scripts, and extend it when a job
comes up twice: the owner asked for the tools to grow as we work.

- **Every new photo, video or PDF goes through `python3 tools/found.py privacy <file>`
  before it is committed.** This repository is public, history included.
- **Before merging, run `python3 tools/found.py check`** (needs `tools/setup.sh --site`).
  It builds the site, runs `node --check` on every inline script, finds missing local
  files and refresh tags on share pages, and scans for hidden locations.
- This file is public too. Never write private or security-sensitive details here.
- The theme's sample content (fake CV, papers, talks, posts, generators) was removed in
  Dec 2026, along with MathJax and polyfill, which no page used. Do not bring them back.
  `tools/` and `generate-card-pages.py` are kept out of the published site by `exclude:`.
- The 77 images no page used were erased in Dec 2026 at the owner's request; they are in the
  history before that merge if one is needed again.
- Before calling an image unused, search for its name **without** the extension: News
  loads videos that way (`video: '/images/jalisco_finding_2026'`).

## Layout

- **Homepage is `_pages/about.md`** (`permalink: /`), not an `index.*`. It is
  self-contained: all its CSS and JS are inline in that one file.
- **Site-wide CSS lives in `_includes/head/custom.html`**, which the default
  layout pulls into `<head>` on every page. Layout shell, masthead and
  navigation styling belong there, not in individual pages.
- Shared width tokens: `--shell-max` (1860px) and `--shell-pad`. Use them for
  any new full-width section rather than inventing another max-width.

### Homepage structure (Nov 2026 refresh)

Top to bottom: `.home-hero` (one dark band: brand lockup, `.hh-headline` with the
rotating word, mission paragraph, one gold `.hh-btn` to `#buscadoras`; the three featured cards sit
in `.hh-featured` on the right, below on screens under 1100px) → `.stats-ribbon` →
timeline → `.gif-strip` ("Platforms", heading above the clips) → FOUND in Action →
Buscadoras → coproduction → partnerships → trailer (moved to the end by the owner, Dec 2026) → closing `.footer`. (The
`.social-section`, "FOUND{in the media}", was removed in Dec 2026 at the owner's
request; coverage lives on the Media page.) Bands alternate dark and light; keep that when adding
a section.

The refresh styles sit under the `HOME REFRESH` comment near the end of the page
`<style>`, so they win ties with the older rules above them. The `Dec 2026 design
pass` block after them is the last one: put new homepage polish there. The version before the refresh is kept on the branch
`backup/home-before-redesign-2026-11-10`.

Theme rules that silently distort the homepage (all neutralised in that block —
do not reintroduce):

- `h1`–`h6` get `margin-top:2em`, and `.page__content h2` a `border-bottom`. That
  was ~100px of dead space and a stray rule above every section title.
- `.page__content p` sets margins and beats a bare class, so a `<p>` styled as a
  headline or centred with `margin:auto` needs `.parent p.class`.
- `body` has `padding-bottom:9em` and the empty `.page__meta` a top margin: a white
  gap between the closing band and the site footer.
- The fixed masthead is 70px tall: sections that are link targets need
  `scroll-margin-top` of at least that.

### Timeline (the `TL` array in `about.md`)

One row per milestone: `{y, m:[EN,ES], k, s:1, h, t:[EN,ES]}`. Keep rows grouped by
year and in date order. `s:1` marks it "Upcoming": remove it once the event has
happened. `h` is a News card id and makes the whole card a "Read" link to
`/news/#<id>`; add it whenever a story exists. Keep texts short: a long one is
clipped by the rail, so check both languages from 861px to 1920px. On desktop the
cards interleave above and below the rail and it opens at the newest end; on phones
it is a year accordion (no year chips).

The dots are joined by **circuit traces** taken from the logo, at the owner's idea:
`tlWire()` draws one SVG from the real dot positions on render and resize (gold main
trace with 45 degree steps, small green side traces, dashed for upcoming). Dots sit
14px above or below the centre line, so change the CSS and `off` together. The year
pills carry the logo's leaf (`TL_LEAF`); phones get a short trace between pills.
The owner found the traces too strong and had them halved (Dec 2026): keep `.tc-main`,
`.tc-next`, `.tc-side` and the phone trace faint; dots and pills stay full strength.
The "Read" link is a pill filled with `--halo-white`, the same translucent white as the
pulsing dot in Platforms, with dark text.

### Design pass (Dec 2026, owner said the general design is Claude's too)

One section heading (serif, same size, gold rule). FOUND in Action and Buscadoras
are full-width bands (`.content-section.bands`), alternating white and pale sage
with Coproduction and Partnerships. Technologies sit in three labelled groups
(`tech-group-1..3` in both dictionaries). Styles are the `Dec 2026 design pass`
block at the end of the homepage `<style>`.

Partner cards show **only the logo and the name**: the owner removed every description
(Dec 2026). Logos keep their real colours (Frontier Tech Hub's symbol, LABCO's green
bar), so never recolour one with a CSS filter. The owner sets the order. `--hm` is an
optional phone height for logos with fine lettering (the collectives).

Order set by the owner: Search Collectives, then the collectives (Guerreros Buscadores,
Siguiendo tu Rastro, Manos Buscadoras, Corazones Robados), then institutions; UNAM sits
right before UNAM Geophysics.

**Search Collectives is the only partner card that opens on click** (owner, Dec
2026), at every screen size: it carries `touch-zoomable` plus `data-zoom-always`.
Never add `touch-zoomable` to a logo card; logo cards have no hover movement either,
because movement reads as "this opens".

Partner logos: trim the margins off a new raster logo into
`images/logos/partners/`, and give the `<img>` a `--h` box height, about
`sqrt(7000 / (width/height))` clamped to 30-68px, so wide and square marks weigh
the same. The wall is 4, 6 or 8 columns above 768px and 2 on phones. Serve images
by site path, not `github.com/...?raw=true`; big originals get a copy in
`images/web/`.

When testing: a Playwright **full-page** screenshot resizes the window, which
throws "Maximum call stack size exceeded" from the theme's menu script, can show
the desktop menu as a hamburger and moves the timeline. It does not happen on
normal loads; judge those with viewport screenshots. Let Google Fonts load, or
text-fit measurements are wrong.

### Full-bleed: two things fight it

The theme reserves large empty margins. Both are already neutralised in
`head/custom.html` — do not reintroduce them:

- `_sass/_page.scss` puts `.page` on a Susy grid (`span(10 of 12 last)` with a
  `suffix(2 of 12)`), reserving ~17% of the viewport, plus `1em` padding on
  `#main`.
- Several pages set their own horizontal `body` padding. That creates gutters
  **and** drags the fixed masthead sideways, because `.masthead` has no `left`
  and so sits at its static position. It also clobbers the top padding that
  clears the nav.

## The FOUND{...} accent

The owner likes the Team intro's `FOUND{Team}` look — "technology in the middle
of stuff, not dominating". Shared classes in `_includes/head/custom.html`: `.fx`
(mono) and `.fxb` (a gold mono brace). **Keep FOUND and the braces as static
markup and let JS swap only an inner span** — News, Team and the bio pages swap
with `textContent`, which would wipe spans inside the swapped element. Used on:
the header-card eyebrows of News, Media, Publications, Team and the bio pages
(`FOUND{News · Impact · Media}` etc.); the homepage heading `FOUND{in Action}`
and the hero `{Highlights}` label (green braces there,
`.fxb-hero`, since the label itself is gold); the Publications chapter bar
(`{17 chapters · free download}`); and the site footer (`© FOUND{2026}`). The
eyebrow is `inline-flex` with a `.5rem` gap, which would split `FOUND { Team }`
apart — `.found-header-eyebrow.fx` zeroes the gap and gives the dot a margin.
Kept deliberately off The Role of Buscadoras, which stays free of code styling.

## News and Media: the look (Dec 2026)

**News, Media, Publications and Team have white backgrounds. Do not tint them.** The
owner first found "both the cards and the backgrounds are white", saw a sage background
on all four pages live, and went back to white.

- News and Media cards stand out through `--card-line` / `--card-shadow` (in
  `_includes/head/custom.html`) and a small gold tick where the picture meets the text,
  which runs the full width on hover. Keep that shadow; the old faint grey one vanished.
- News badges use FOUND greens and gold only, no blue, purple or red.
- Media cards: outlet, title, then a foot with the type and an arrow (up-right leaves the
  site, chevron stays on it). No underlines: the theme adds them to every `.archive a`.
- Media photos are loaded from the outlets' own servers (`imageCache`). When one fails the
  card keeps a dark green tile with the outlet's initials, so **check both states**. A card
  with its own local picture (`has-image`) is never given a remote one as well. An outlet's
  small logo in place of a photo gets `card-img-wrap--logo`.
- Both Associated Press cards use FOUND's own photos (`media-thumb-ap-pigs.jpg`, `media-thumb-ap-drone-fog.jpg`):
  AP's server withdrew the old ones and sent a grey "Image" tile instead (Dec 2026). When an outlet's photo
  breaks, use one of ours the same way (done for the LA Times and Science too). An outlet can answer with a placeholder, so look at the page itself.

## Navigation

`_includes/masthead.html` carries the FOUND mark (`images/logo_FOUND_mark.png`)
beside the wordmark.

**`.visible-links` must shrink-wrap.** `assets/js/plugins/jquery.greedy-navigation.js`
compares `$vlinks.width()` against the available space and moves links into the
hidden menu while it overflows. A full-width `display:flex` container makes that
always true, so the script silently evacuates *every* link into the hamburger.
Use `display:inline-flex` with `width:auto`.

## Languages

English and Spanish only — no other locales.

- Every page with a toggle (`about`, `news`, `media`, `publications`,
  `team`) stores the choice under the single key **`found-lang`**,
  so one choice follows the reader across the site. Some pages still read a
  legacy per-page key as a fallback; keep writing to `found-lang`.
- Translations are dictionaries keyed by element `id`; `setLanguage` walks the
  keys and sets `innerHTML`/`textContent`. To add translatable copy, give the
  element an id and add it to both dictionaries.
- Where one piece of content is rendered twice (e.g. the "four ways of seeing"
  SVG and its small-screen card list), copy the text from the primary element in
  JS after each language switch rather than duplicating strings.

**Never translate people's names.** For role titles, avoid guessing someone's
gender: prefer forms that do not require one, and follow the site's own existing
Spanish where it already establishes a form.

## Editing these pages

- Inline `<script>` blocks must be wrapped in `{% raw %}` / `{% endraw %}`;
  Liquid runs before kramdown and will otherwise eat `{{` and `{%`.
- Avoid blank lines inside `<style>` and `<script>` blocks.
- **Never use `//` line comments in inline scripts; use `/* */`.** The default
  layout is `layout: compress`, which joins the whole page onto one line in the
  real build, so a `//` comment swallows the rest of its script. That is what
  broke the EN/ES toggle on Publications in Dec 2026 ("Unexpected end of
  input" in the console; nothing switched). After building, extract every
  inline `<script>` from `/tmp/_site/<page>/index.html` and run `node --check`
  on it, and click ES in Playwright and confirm the text actually changes.
- Check for stray `{{` before committing.

### The theme outranks your page CSS more often than you expect

Page-level styles sit in an inline `<style>`, so they win ties on order — but a
bare class (0,1,0) loses to the theme's compound selectors. These three have
each silently overridden new styling:

| Theme rule | Where | Beats |
|---|---|---|
| `.archive a { text-decoration: underline }` | `_sass/_archive.scss` | any `.my-btn` |
| `.page__content a { text-decoration: underline }` | `_sass/_page.scss` | any `.my-btn` |
| `input[type="search"] { box-sizing: content-box }` | `_sass/_reset.scss` | any `.my-input` |

Note most custom pages render inside `.archive`, **not** `.page__content` — but the
homepage (`about.md`) renders inside `.page__content` — check
which wrapper you are actually in before writing a defensive selector. Confirm
with `getComputedStyle` rather than by eye; all three of these look like
"my CSS didn't apply".

### Render content in HTML, not from JS

The Volume 1 chapter list was first built by a JS renderer writing into an empty
`<div>`. It built correctly and passed every local check, but on the owner's
browser the script did not run and the section was simply **empty** — header,
search box and nothing else. Nothing in the build was wrong, and it is not
reproducible from here.

So: emit the content as real HTML and let JS only enhance it. The chapter list
now uses native `<details>`/`<summary>`, so every chapter opens and every PDF
downloads with JavaScript switched off entirely; each translatable node carries
`data-en` / `data-es` and JS swaps `textContent` on a language click. Controls
that genuinely need JS (filter, expand-all, copy) are hidden by default and
revealed by a `.bk-js` class the script adds to the section.

Test it: Playwright with `javaScriptEnabled: false` must still show every
item and download link (18 + 17 + 17 for volumes 3, 2 and 1).

### Publications page structure (Dec 2026: volumes 2 and 3)

Top to bottom: header card → **The Books** (`#books`) → Articles → Blogs.
Inside The Books, set by the owner: the **Highlights** block (`.hl-block#highlights`,
a dark green band) and then the volumes **newest first: 3, 2, 1**
(`.bk-vol#volume-3|2|1`).

**Design refresh (Dec 2026, owner asked for clearer separation).** The styles are one
block at the end of the page `<style>`, under `PUBLICATIONS REFRESH`. Each section head
has the title plus a one-line `.pub-lede` (`data-en`/`data-es`), and a hairline
separates the sections. The three volumes sit inside `.bk-shelf`, a light sage band
labelled "The volumes" / "Los volúmenes", the light counterpart of the dark
Highlights band. Each volume has a coloured left "spine" and a matching Volume pill,
taken from its cover (`--vol`: vol. 1 purple `#605d96`, a deeper shade of the cover's pale lavender `#b1afc5` so it stays legible, vol. 2 sage `#4f7f4f`, vol. 3
olive gold `#9a8a2c`). No emoji icons anywhere on the page. Articles are a
two-column grid (`.pub-grid--articles`) with a coloured left edge by `data-kind`:
interview gold, peer-reviewed green, chapter teal. Blogs (`.pub-grid--blogs`) are
four across from 1200px, two below that, and rows with a square photo on phones, as
on Media. On both, the whole card is the link (stretched `::after` on the title link)
with a "Read ↗" / "Leer ↗" foot. Articles and Blogs are `.bk-scope` too, so their
`data-en`/`data-es` strings switch with the books' script, while the older id
dictionary still handles titles, badges and metas. The theme's 9em body padding is
removed at every width on this page, so there is no blank band above the footer.
At 360px the Highlights buttons drop their icons so the Spanish "Abrir en el
navegador" fits inside the card.

Highlights holds exactly two cards, side by side on laptops and tablets and
stacked but both on one phone screen (check on iPhone 13 that the second card
ends inside the 664px viewport): Luis Fondebrider's prologue to vol. 2 and the
vol. 2 introduction. Fondebrider's byline reads "Independent Forensic Anthropology
Advisor, co-founder of the Argentine Forensic Anthropology Team (EAAF), nominated for
the Nobel Peace Prize in 2020 · FOUND advisor" (owner's wording), after a small
green "Prologue –" / "Prólogo –" label (`.hl-kind`); the introduction card uses the same pair, green "Introduction –" label plus "By the heads of" in the name's dark bold (`.hl-inst-by`, no gold underline: that marks the link). The introduction card
names the nine institutions up front under "Introduction – By the heads of" /
"Introducción – Por titulares de", in the owner's short forms ("Embajada
Británica en México", "Unidad de Búsqueda de Colombia (UBPD)", "Comisión de
Búsqueda de Jalisco"; `.hl-inst-list`); clicking them opens the list of the
nine signatories, whose full titles stay there.
Measure the phone fit from the first card's top placed just under the 70px
masthead (594px available on iPhone 13): the Spanish is longest. Each card has a
pull quote, the byline, Download / Open buttons and a "How to cite" disclosure
below them. The owner asked for no book covers, no full-text reader, no `{…}`
lede and no "Prologue · Volume 2" source link in this block: the citation
already names the volume, and that is enough.

Every `.bk-vol` has the same markup as Volume 1 and carries `data-total` (all
`.bk-ch` items, front matter included); the script wires search, expand-all,
count and cover-click per volume by class (no ids). `.bk-scope` marks sections
whose `data-en`/`data-es` the script swaps. Vol. 2's list opens with the
prologue (P) and introduction (I), vol. 3's with its prologue (Graciela Gudiño
Cabrera), as `.bk-ch-front` items under their own part heading.

Each volume card carries a `.bk-coord` line under the series title naming its coordinators as the
cover lists them (vols 2 and 3: Ávila Barrientos, Silván Cárdenas, Moctezuma, Santana Castellón,
Chávez González; vol. 1: Ávila Barrientos, Chávez González, Silván Cárdenas). Each volume card's meta line is only the year and the **CentroGeo ISBN** (`2026 · ISBN: …`;
the owner dropped "Gobierno de Jalisco & CentroGeo" there in Dec 2026). The ISBNs: vol. 1 978-607-59992-1-0,
vol. 2 978-607-59992-8-9, vol. 3 978-607-59992-9-6; the books also carry
Gobierno de Jalisco ISBNs, which we do not show. Each card also shows the volume's own name as the
title, and its flat cover (`images/libro-vol1|2|3-cover-web.jpg`, rendered from
page 1 of each PDF). Say "experimental sites" (not "research plots") for the
polígonos, in English and Spanish ("sitios de experimentación").

Each chapter list ends with a **complete book** row (`.bk-full`, outside `.bk-list`
so search and expand-all leave it alone) linking
`files/libro-volN/interpretar-la-naturaleza-volN-completo.pdf` (vol. 1 33MB / 704 pp,
vol. 2 16MB / 362 pp, vol. 3 22MB / 466 pp). They were made with the same image
recompression as the chapters; the covers of vols 2 and 3 carried ~15MB of shared
vector art, so those two pages (first and last) were rasterised at 150 dpi, which
halved the files. Update the MB figure in the row if a file is replaced.

Vols 2 and 3 were generated from the InDesign PDFs: each chapter PDF starts at
its "Capítulo N" divider and stops before the closing ornament and
part-divider pages, images recompressed to ~130 dpi JPEG (the 250/312MB books
became 12MB and 19MB).

### Phones and tablets: the section pages have real small-screen layouts

Until Nov 2026 **News, Media, Publications and Team** pinned
`<meta name="viewport" content="width=1200">` and showed the desktop layout
scaled down. The owner then asked for them to be phone friendly like the
homepage, so the pin is gone from all four and from the bio pages. Do not put it
back.

- **Shared header card** (`_includes/head/custom.html`, the `max-width:600px`
  block at the end): one compact row, 58px logo tile left, eyebrow and `<h1>`
  right, EN/ES top right. The selectors carry a `body` prefix on purpose: News
  and Media keep their own header CSS in the page, which loads later and would
  otherwise win.
- **Each page's phone rules** are one block at the end of that page's `<style>`.
  News: the pop-up starts below the 70px masthead at every width (the masthead sits above the
  overlay, so a centred pop-up hides its close button). Media: each card is a
  row, 104px thumbnail left. Publications: tighter cards, chevron pinned in the
  chapter bar. Team: one column, each card a row (avatar, text, collective logo).
  Bio: portrait above the text.
- **Tablets (601-900px)** get two columns on News, Media and Publications. The
  pages' older `max-width:900px` rules force one column, which is right for a
  phone and far too wide at 768px.
- The same block removes the theme's `9em` body padding on these pages (via
  `body:has(...)`), which left a tall empty band above the footer.

Test with device profiles (`devices['iPhone 13']`, `['Galaxy S8']`,
`['iPad Mini']`) as well as 1440px, in both languages, and check
`document.documentElement.scrollWidth` equals the viewport width. Desktop must
stay pixel-identical when only phone rules change: build `origin/master` to a
second folder and diff full-page screenshots (looping card videos differ by a
frame, nothing else should).

## Verifying before you push

There is no `.github/workflows` — GitHub Pages runs its own legacy build, and a
failure means the site silently keeps serving the last good build. Build locally
first:

```sh
gem install jekyll -v 3.10.0 jekyll-paginate jekyll-sitemap jekyll-gist \
    jekyll-feed jekyll-redirect-from jekyll-include-cache kramdown-parser-gfm
# run from a directory with no Gemfile, or Jekyll tries to load github-pages
cd /tmp && jekyll build --safe --source <repo> --destination /tmp/_site
```

Then serve `/tmp/_site` and check in a browser at 1440px and 390px, in both
languages. Note that `base_path` renders as the absolute production URL, so
local previews need those requests routed back to the built site.

Check the deployed result with the GitHub Actions API: the "pages build and
deployment" run for the merge commit must be `success`. Its logs are not
retrievable, so a green local `jekyll build --safe` is the real safety net.

### When the deploy times out

The run has two jobs. `build` can pass while `deploy` fails: GitHub copies the
built site and aborts after 10 minutes ("Timeout reached, aborting!" in the
deploy job log, which *is* retrievable with `get_job_logs`). On 10 Nov 2026 the
homepage refresh hit this four times in a row, at 282MB and again at 125MB; the
next re-run then deployed in 43 seconds. So the timeouts were GitHub being slow,
not the site's size. A green `build` job with a timed-out `deploy` is not a
problem with the change: re-run the failed job (`rerun_failed_jobs`), and if it
keeps timing out, wait and re-run later. Never push an empty commit to force it.
The live site keeps serving the last good deploy meanwhile.

Heavy files no page references are still listed under `exclude:` in
`_config.yml` (old GIF originals, 157MB): they stay in the repository but are not
published, which keeps the site at ~125MB. When a large original is replaced by a
lighter version, add the original to that list.

### Moving belts

Strips marked `data-belt` (the "FOUND in Action" photos, all widths) or
`data-belt-mobile` (the gif strip under the timeline, phones only) are plain
swipeable rows in HTML. `setupBelts()` in `about.md` clones the items once and
drifts the row right-to-left by advancing `scrollLeft`, not with a CSS
transform, to keep layout simple. It pauses on hover, touch and zoom, and stays still
under reduced motion.

Tap-to-zoom (`.touch-zoomable`, phones only) opens a separate lightbox
appended to `<body>` — never make the element itself `position:fixed`: the
`.reveal` sections carry transforms, which trap fixed children, and the old
version also locked body scroll. The lightbox closes on tap, swipe or scroll.
The documentary trailer is a poster button that only inserts the YouTube
iframe (`playsinline=1`) when tapped, so a scroll gesture over it can no longer
hit YouTube's own links and open the app.

## Page headers

News, Media, Publications and Team open with the same header card, modelled on
News: the FOUND pin-and-leaf logo (`images/logo_FOUND_leaf.png`, transparent, no
wordmark) in an 88px white tile (`.found-logo-tile`, `object-fit:contain`) on the
left, then an eyebrow and the `<h1>`. **EN/ES sit inside the card, top right** —
the `.lang-toggle` markup goes inside the `<header>` on every page, and shared
rules in `_includes/head/custom.html` place and style it (they override each
page's older `.lang-toggle` CSS). Publications and Team use `.found-header`,
whose CSS there mirrors News's own `.news-header` copy; keep the two in step.
Page shells use `padding:0 var(--shell-pad)` so every header lands at the same
x and width (32px/1377px at 1440, 14px/363px at 390). Do not reintroduce the
cream `Found_logo.jpg` there.
The logo tile is a link home (`a.found-logo-home`) that grows slightly on hover, like the masthead mark
(owner, Dec 2026); keep that on any new page.

## Team page cards

Each person on `team.md` is a `.team-member` card: a `.team-avatar` circle (initials
written in the HTML, or the portrait `<img>` when one exists), name, role, and a
`.bio-link` when there is a bio page. The Direction group carries
`.team-group--lead` (three larger cards). Page order, set by the owner: Advisors
(the three buscadoras first: María del Carmen Meza Ponce, Guillermina Camacho,
Indira Navarro; Mariela Garfias right after Luis Fondebrider; the two Jalisco Search
Commission members last), Contributors, then Direction at the very end, holding
only the two co-directors: Miguel Moctezuma, then José Luis Silván. Add a person by copying a card.
A search-collective member's card also carries the collective's logo as
`<img class="team-logo">` (top-right corner, from `images/logos/`, ~240px PNG) —
never in the avatar circle, which is reserved for the person's portrait.

## Team bio pages

A team member with a full biography gets their own page at
`/team/<first-last>/` (e.g. `_pages/team-luis-fondebrider.md`, served at
`found-project.org/team/luis-fondebrider/`). Copy that file for the next one.
It reuses the shared header card, wraps content in `.team-page` (so the theme's
duplicate `page__title` stays hidden); on phones the portrait stacks above the
text. Both language versions of the bio are real HTML blocks (`lang="en"` /
`lang="es" hidden`), so the English one shows with JS off. On `team.md`, link the
name and add a `.bio-link` "Read bio →" with an id in the `T` dictionary.
The owner supplies source bios; paraphrase them (not literal) and show the
draft in EN and ES for approval before posting. Portraits go in `images/team/<first-last>.jpg`
(square, ~600px, flattened onto white, well under 100KB) and sit in the bio card
beside the text.

## Link previews

`og_image` in `_config.yml` is `images/og-found.png` (1200x630, the full
pin-and-wordmark logo `images/logo_FOUND_pin.png` on white). The theme's
`seo.html` only emitted page header images, so it now falls back to
`og_image` for `og:image` and a large Twitter card.

## Event cards and the homepage feature

An event is a News card (`newsCards` in `_pages/news.md`) with `fullImage: true`,
a 1200x630 image (also its link preview), the partner logos in a
`<div class="partner-logos">` row and a `<a class="register-btn">` to the
registration page, in both `en` and `es`. Partner logos live in `images/logos/`
(trimmed PNGs on white, 160px tall). Give it a share page at
`news/cards/<id>/index.html` (copy an existing one).

**Share pages and LinkedIn.** A share page must never carry `<meta http-equiv="refresh">`
and its `canonical` and `og:url` must be the share page itself
(`https://found-project.org/news/cards/<id>/`). LinkedIn follows a refresh or a
canonical pointing at `/news/#<id>` and then shows the News page's generic logo
instead of the card image (fixed on every share page, Dec 2026). Visitors are
sent on by the page's `location.href` script, which crawlers don't run.
`og:image` must be an absolute found-project.org URL to the 1200x630 JPEG. After
a change, LinkedIn keeps its old preview until the link is re-inspected at
linkedin.com/post-inspector. The homepage hero's
`.featured-row` (in `about.md`, inside `.hh-featured`) holds the featured item: a `.featured-pub-card`
with ids `featured-pub-eyebrow|title|meta|link` in both dictionaries, linking to
the News card (`/news/#<id>`); an event's image goes inside that card as
`<span class="featured-pub-img">` (an image, or a looping `<video>` inside
`.featured-pub-vid`). The cards carry no dates (owner, Dec 2026), and the Spanish label is
`{Destacadas}`. The row holds **three** small highlighted cards, left
to right: the books, volumes 2 and 3 (ids `featured3-*`), BBC Newshour
(`featured-pub-*`) and the Jalisco machine-learning finding (`featured2-*`). The
owner wants all three visible at once on a laptop: check that they end inside a
1280x640 viewport in Spanish, the longest. At 700px and under each card is a
compact row with its image on the left.

The Tree of Hope video lives in **The Role of Buscadoras**, fixed beside the heading
and text (`.buscadoras-intro`, text left, `figure.belt-still` right); the moving photo
strip runs full width below it. The owner dislikes any blurred or faded edge on the
strip. On phones the order is text, video, strip.

The "Ethics in their own words (videos)" box there shows a still of both speakers while it is
closed (`.ethics-peek`, `images/web/ethics_buscadoras_oxford_2026.jpg`); it gives way to the videos
when the box opens. The owner likes seeing parts of the videos before opening. The News card
`ethics-buscadoras-oxford-2026` uses the same picture, so change both together.

The books card (`books-volumes-2-3-2026`, Dec 2026) announces volumes 2 and 3: its
image `images/news_books_vol2_vol3_2026.jpg` sets both covers side by side on
the site green (an overlap hid vol. 2's title), and its pop-up ends with a
`register-btn` to `/publications/#books`. Just above the button sits Cami's photo
(María del Carmen Meza Ponce, Manos Buscadoras de Jalisco, co-author of vol. 2 ch. 5
with Miguel Moctezuma): a tall phone photo of her page in the book, kept narrow by
`figure.fig-tall` (max 360px, centred); her own words on it stay untranslated. The owner wants news cards short.
It also carries the press coverage of the FIL presentation ("In the press": the outlets, then CentroGeo as
co-publisher). The owner wants **one card per story, shown in both places**: the News card holds everything and a
Media card links to it (`/news/#<id>`), as with BBC Newshour. Do not make a second News card for coverage. The one
exception, at the owner's request: CentroGeo's announcement also has its own Media card, between the books and Museo Medellín.

### Slides on News

When the owner sends a finished set of social slides (4:5, 1080x1350), a News card can carry
`slides: [paths]` plus `slideAlts: [...]` in both `en` and `es`: the pop-up opens on a swipeable row
with arrows (`setupSlides()`). On phones the arrows sit in the dark strip above the slide so they
never cover the words. `image` stays a clean 1200x630 photo for the grid and the link preview. The
first one is `jorge-bear-2026` (Dec 2026), placed just before the books card at the owner's request.

### Instagram posts on News

A News card can carry `instagram: '<post id>'` (the code in `instagram.com/p/<id>/`):
the pop-up then embeds the post below the card text with Instagram's `embed.js`,
which loads only when such a card opens, and shows a "View this post on Instagram"
link until it does. The first one is `manos-buscadoras-ai-search-2026` (Nov 2026).
This sandbox cannot fetch Instagram (posts, captions, images), and its headless
browser cannot finish drawing the embed: ask the owner for screenshots of the
caption and slides, and crop the tile image from those. Quote the buscadoras'
own words rather than paraphrasing them.

## Files and downloads

`files/` is served as-is by Pages, so anything in it is downloadable at
`found-project.org/files/...`. The book's chapters live in
`files/libro-vol1/` (17 chapter PDFs plus the index, ~45MB), `files/libro-vol2/`
(15 chapters, the Fondebrider prologue and the introduction, 12MB) and
`files/libro-vol3/` (17 chapters and the prologue, 19MB). Chapter titles,
authors, page ranges and Harvard citations are plain HTML in
`_pages/publications.md` (one `<details class="bk-ch">` per chapter, with
`data-en` / `data-es` on each string), so correct a chapter there.

## Images

Large source images live in `images/`; several are 6–23MB. Optimise before
referencing anything new on a page (`images/in-the-flowers-web.jpg` is a 329KB
web version of a 6MB PNG). Many `<img>` tags point at
`raw.githubusercontent.com` pinned to a commit — that works, but new assets are
better referenced by site-relative path.

### Search sites: never publish exact locations

Screenshots of Espacio Clandestino, Global Index Mapper or drone tools can carry
the coordinates of a search or recovery site (e.g. the "Carga puntos" text box).
Blur or pixelate them before publishing, and tell the owner you did.

### Small or soft photos

When only a low-resolution or heavily compressed photo exists (e.g. the four
documentary stills, ~490x265 each), upscale it with OpenCV's EDSR x4 model
(`opencv-contrib-python-headless`; weights `EDSR_x4.pb` from the
Saafke/EDSR_Tensorflow repo), after a light `fastNlMeansDenoisingColored` pass,
then blend ~25% of a plain Lanczos upscale back in so skin and fabric keep their
texture, and cut to the exact display size with a mild unsharp mask. In this
sandbox `pip` stalls because PyPI is in `NO_PROXY`; run it with
`NO_PROXY=localhost,127.0.0.1`.

### Animated images

The homepage loads **no GIFs**: the five it used (68MB together) are looping
videos (`site_360`, `ndai5`, `areas_de_busqueda`, `clandestine_space`,
`mothers_walking`, each `.webm` + `.mp4` + `.jpg` poster in `images/`, under 4MB
in total). `setupVideos()` in `about.md` pauses any `video[autoplay]` that is off
screen. The original `.gif` files are still in `images/` but excluded from the
published site (see "When the deploy times out").

GIFs sent in the chat arrive as a single still frame — ask the owner to upload
the file to `images/` on GitHub instead. Large GIFs go on the page as a looping
muted video (`ffmpeg` to `.webm` VP9 + `.mp4` H.264, both as `<source>`s, with
a still `poster`): the 11.5MB Tree of Hope GIF became ~1MB each. News cards take
a `video:` field (path without extension) alongside `image:` for this.
