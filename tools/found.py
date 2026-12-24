#!/usr/bin/env python3
"""FOUND media toolkit: photos, videos, and privacy checks.

Run `python3 tools/found.py --help`, or `python3 tools/found.py card --help`.
Originals are never overwritten (only `privacy --fix` edits in place, because
that is its job) and every export is written without hidden metadata.
"""
import argparse, hashlib, html, os, re, shutil, subprocess, sys, tempfile, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YUNET = ROOT / "tools/models/face_detection_yunet_2023mar.onnx"
EDSR_URL = "https://raw.githubusercontent.com/Saafke/EDSR_Tensorflow/master/models/EDSR_x4.pb"
EDSR_SHA = "dd35ce3cae53ecee2d16045e08a932c3e7242d641bb65cb971d123e06904347f"
GREEN, WHITE = (15, 45, 34), (255, 255, 255)
IMAGES = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic", ".gif"}
VIDEOS = {".mp4", ".mov", ".webm", ".m4v", ".avi", ".mkv"}


def die(msg):
    sys.exit(f"error: {msg}")


def target(src, out, force=False):
    """Check an output path: never the original, never a silent overwrite."""
    out = Path(out)
    if out.exists() and src and out.resolve() == Path(src).resolve():
        die("the output is the original file; choose another name")
    if out.exists() and not force:
        die(f"{out} already exists (use --force to replace it)")
    out.parent.mkdir(parents=True, exist_ok=True)
    return out


def ffmpeg(*args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)],
                       stdin=subprocess.DEVNULL, capture_output=True, text=True)
    if r.returncode:
        die("ffmpeg: " + r.stderr.strip()[-800:])


def probe(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
                        "-of", "json", str(src)], capture_output=True, text=True)
    if r.returncode:
        die(f"cannot read {src}: {r.stderr.strip()}")
    import json
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    return {"w": v.get("width"), "h": v.get("height"), "dur": float(d["format"].get("duration", 0)),
            "audio": any(s["codec_type"] == "audio" for s in d["streams"])}


# ---------------------------------------------------------------- photos

def load(path):
    from PIL import Image, ImageOps
    if not Path(path).exists():
        die(f"{path} not found")
    return ImageOps.exif_transpose(Image.open(path))  # apply phone rotation before dropping EXIF


def flat(im, bg=WHITE):
    """Flatten transparency and convert wide-gamut phone photos to plain sRGB."""
    from PIL import Image, ImageCms
    import io
    icc = im.info.get("icc_profile")
    if im.mode in ("RGBA", "LA", "P", "PA"):
        im = im.convert("RGBA")
        base = Image.new("RGBA", im.size, bg + (255,))
        im = Image.alpha_composite(base, im)
    im = im.convert("RGB")
    if icc:
        try:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)),
                                           ImageCms.createProfile("sRGB"))
        except ImageCms.PyCMSError:
            pass
    return im


def save(im, out, max_kb=None):
    """Save with no EXIF, GPS or colour profile. JPEG quality drops until max_kb is met."""
    from PIL import Image
    clean = Image.new(im.mode, im.size)
    clean.paste(im)
    if out.suffix.lower() in (".jpg", ".jpeg"):
        clean = clean.convert("RGB")
        for q in range(86, 44, -5):
            clean.save(out, quality=q, optimize=True, progressive=True)
            if not max_kb or out.stat().st_size <= max_kb * 1024:
                break
        else:
            print(f"note: still over {max_kb} KB at the lowest acceptable quality; use a smaller --width")
    else:
        clean.save(out, optimize=True)
    print(f"{out}  {im.width}x{im.height}  {out.stat().st_size // 1024} KB")


def cover(im, w, h, focus=(0.5, 0.5)):
    from PIL import Image, ImageOps
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=focus)


def pair(text, sep=",", n=2, kind=float):
    try:
        v = [kind(x) for x in text.split(sep)]
        assert len(v) == n
        return v
    except (ValueError, AssertionError):
        raise argparse.ArgumentTypeError(f"expected {n} numbers separated by '{sep}', got {text!r}")


def cmd_web(a):
    from PIL import Image
    im = flat(load(a.src))
    if im.width > a.width:
        im = im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS)
    save(im, target(a.src, a.out, a.force), a.max_kb)


def cmd_card(a):
    """1200x630 image for a News card and its link preview."""
    from PIL import Image, ImageFilter
    im = flat(load(a.src))
    if a.fit:  # whole picture on the site green, for posters and book pages
        im.thumbnail((1200 - 80, 630 - 80), Image.LANCZOS)
        bg = Image.new("RGB", (1200, 630), GREEN)
        shadow = Image.new("L", (1200, 630), 0)
        x, y = (1200 - im.width) // 2, (630 - im.height) // 2
        shadow.paste(150, (x + 6, y + 10, x + 6 + im.width, y + 10 + im.height))
        bg.paste((4, 20, 15), mask=shadow.filter(ImageFilter.GaussianBlur(16)))
        bg.paste(im, (x, y))
        im = bg
    else:
        if im.width < 1200 or im.height < 630:
            print("note: the photo is smaller than the card; consider `enhance` first")
        im = cover(im, 1200, 630, a.focus)
    if a.logo:
        logo = Image.open(ROOT / "images/logo_FOUND_white_greenleaf.png").convert("RGBA")
        logo.thumbnail((1000, 130), Image.LANCZOS)
        # Shade the corner so the white wordmark reads on bright photos.
        shade = Image.new("L", (1200, 630), 0)
        cx, cy = 1200 - 36 - logo.width // 2, 630 - 32 - logo.height // 2
        shade.paste(235, (cx - 75, cy - 90, 1200, 630))
        im.paste(GREEN, mask=shade.filter(ImageFilter.GaussianBlur(38)))
        im.paste(logo, (1200 - logo.width - 36, 630 - logo.height - 32), logo)
    save(im, target(a.src, a.out, a.force), 300)


def cmd_portrait(a):
    """600x600 portrait for the Team page, centred on the face."""
    import numpy as np
    im = flat(load(a.src))
    faces = find_faces(np.asarray(im)[:, :, ::-1])
    if faces and not a.focus:
        x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
        side = min(im.width, im.height, round(h * a.room))
        cx, cy = x + w / 2, y + h * 0.55
        left = min(max(0, round(cx - side / 2)), im.width - side)
        top = min(max(0, round(cy - side / 2)), im.height - side)
        im = im.crop((left, top, left + side, top + side))
        print(f"{len(faces)} face(s) found, used the largest. Check it is the person and not a photo on a shirt or placard; "
              "if so, crop by hand with --focus.")
    elif not faces:
        print("note: no face found; cropped from the centre, use --focus to adjust")
    save(cover(im, 600, 600, a.focus or (0.5, 0.5)), target(a.src, a.out, a.force), 95)


def cmd_logo(a):
    """Trim the empty margins off a logo. Colours are never changed."""
    from PIL import Image, ImageChops
    im = load(a.src).convert("RGBA")
    if im.getchannel("A").getextrema()[0] < 250:
        box = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    else:
        rgb = im.convert("RGB")
        diff = ImageChops.difference(rgb, Image.new("RGB", im.size, rgb.getpixel((0, 0)))).convert("L")
        box = diff.point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box:
        die("the logo looks empty")
    im = im.crop(box)
    if im.height > a.height:
        im = im.resize((round(im.width * a.height / im.height), a.height), Image.LANCZOS)
    save(im, target(a.src, a.out, a.force))
    h = min(68, max(30, round((7000 / (im.width / im.height)) ** 0.5)))
    print(f"partner wall: use style=\"--h:{h}px\" on the <img>")


def edsr_model():
    cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "found/EDSR_x4.pb"
    if not cache.exists():
        print("downloading the upscaling model (37 MB, once)...")
        cache.parent.mkdir(parents=True, exist_ok=True)
        tmp = cache.with_suffix(".part")
        with urllib.request.urlopen(EDSR_URL, timeout=120) as r, open(tmp, "wb") as f:
            shutil.copyfileobj(r, f)
        tmp.rename(cache)
    if hashlib.sha256(cache.read_bytes()).hexdigest() != EDSR_SHA:
        cache.unlink()
        die("the upscaling model did not match its checksum and was removed; try again")
    return cache


def cmd_enhance(a):
    """Clean and sharpen a small or soft photo without inventing detail in faces."""
    import cv2, numpy as np
    from PIL import Image
    img = np.asarray(flat(load(a.src)))[:, :, ::-1].copy()
    if a.denoise:
        img = cv2.fastNlMeansDenoisingColored(img, None, a.denoise, a.denoise, 7, 21)
    if a.light:  # gentle local contrast on lightness only, so skin tones keep their colour
        L, A, B = cv2.split(cv2.cvtColor(img, cv2.COLOR_BGR2LAB))
        eq = cv2.createCLAHE(clipLimit=1.6, tileGridSize=(8, 8)).apply(L)
        img = cv2.cvtColor(cv2.merge([cv2.addWeighted(L, 0.5, eq, 0.5, 0), A, B]), cv2.COLOR_LAB2BGR)
    if a.upscale:
        h, w = img.shape[:2]
        if w * h > 1_200_000:
            die("this photo is already large; upscaling is for small ones. Drop --upscale")
        sr = cv2.dnn_superres.DnnSuperResImpl_create()
        sr.readModel(str(edsr_model()))
        sr.setModel("edsr", 4)
        up = sr.upsample(img)
        plain = cv2.resize(img, (w * 4, h * 4), interpolation=cv2.INTER_LANCZOS4)
        img = cv2.addWeighted(up, 0.75, plain, 0.25, 0)  # keeps real skin and fabric texture
    if a.width and a.width < img.shape[1]:
        img = cv2.resize(img, (a.width, round(img.shape[0] * a.width / img.shape[1])), interpolation=cv2.INTER_AREA)
    img = cv2.addWeighted(img, 1.35, cv2.GaussianBlur(img, (0, 0), 1.1), -0.35, 0)
    save(Image.fromarray(img[:, :, ::-1]), target(a.src, a.out, a.force))


# ---------------------------------------------------------------- hiding faces and places

def find_faces(bgr, score=0.55):
    """Faces as (x, y, w, h). Looks at several sizes, so small background faces count too."""
    import cv2
    H, W = bgr.shape[:2]
    found = []
    for side in (640, 1280, 2200):
        s = min(side / max(H, W), 2.0)
        im = cv2.resize(bgr, (max(1, round(W * s)), max(1, round(H * s))))
        det = cv2.FaceDetectorYN.create(str(YUNET), "", (im.shape[1], im.shape[0]), score, 0.3, 500)
        faces = det.detect(im)[1]
        for f in (faces if faces is not None else []):
            x, y, w, h = (float(v) / s for v in f[:4])
            cx, cy = x + w / 2, y + h / 2
            if not any(abs(cx - (X + W2 / 2)) < max(w, W2) / 2 and abs(cy - (Y + H2 / 2)) < max(h, H2) / 2
                       for X, Y, W2, H2 in found):
                found.append((x, y, w, h))
    return found


def cmd_hide(a):
    """Cover faces and/or areas (coordinates, plates, names) so they cannot be recovered."""
    import cv2, numpy as np
    from PIL import Image
    if not (a.faces or a.box):
        die("say what to hide: --faces, or --box x,y,width,height (repeatable)")
    out = target(a.src, a.out, a.force)
    img = np.asarray(flat(load(a.src)))[:, :, ::-1].copy()
    H, W = img.shape[:2]
    for x, y, w, h in a.box or []:
        if x < 0 or y < 0 or w <= 0 or h <= 0 or x + w > W or y + h > H:
            die(f"box {x},{y},{w},{h} is outside the {W}x{H} image")
        # One flat colour. Blurred or pixelated digits can be worked back out; this cannot.
        img[y:y + h, x:x + w] = np.median(img[y:y + h, x:x + w].reshape(-1, 3), axis=0)
    n = 0
    if a.faces:
        for x, y, w, h in find_faces(img, a.score):
            pad_w, pad_h = w * 0.25, h * 0.25
            x0, y0 = max(0, int(x - pad_w)), max(0, int(y - pad_h))
            x1, y1 = min(W, int(x + w + pad_w)), min(H, int(y + h + pad_h))
            roi = img[y0:y1, x0:x1]
            tiny = cv2.resize(roi, (5, 5), interpolation=cv2.INTER_AREA)
            soft = cv2.resize(tiny, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
            mask = np.zeros(roi.shape[:2], np.uint8)
            cv2.ellipse(mask, ((x1 - x0) // 2, (y1 - y0) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 255, -1)
            roi[mask > 0] = soft[mask > 0]
            n += 1
        print(f"{n} face(s) hidden. Look at the result: turned, covered or tiny faces can be missed; use --box for those.\n"
              "Photos of disappeared people on shirts and placards are hidden too. Families often want them seen: ask.")
    save(Image.fromarray(img[:, :, ::-1]), out)


def cmd_video_hide(a):
    """Cover fixed areas of a video, e.g. a coordinate box in a platform recording."""
    p = probe(a.src)
    draws = []
    for x, y, w, h in a.box:
        if x < 0 or y < 0 or w <= 0 or h <= 0 or x + w > p["w"] or y + h > p["h"]:
            die(f"box {x},{y},{w},{h} is outside the {p['w']}x{p['h']} video")
        when = f":enable='between(t,{a.start},{a.end})'" if a.end is not None else (f":enable='gte(t,{a.start})'" if a.start else "")
        draws.append(f"drawbox=x={x}:y={y}:w={w}:h={h}:color=0x0f2d22:t=fill{when}")
    encode(a.src, target(a.src, a.out, a.force), draws)
    print("The cover does not follow movement: watch the whole result before publishing.")


# ---------------------------------------------------------------- video

X264 = ["-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        "-map_metadata", "-1", "-map_chapters", "-1"]


def encode(src, out, filters, pre=(), level_audio=False):
    audio = ["-c:a", "aac", "-b:a", "160k", "-ar", "48000"] + (["-af", "loudnorm=I=-16:TP=-1.5:LRA=11"] if level_audio else [])
    filters = [*filters, "scale=trunc(iw/2)*2:trunc(ih/2)*2"]
    ffmpeg(*pre, "-i", src, "-map", "0:v:0", "-map", "0:a:0?", "-vf", ",".join(filters), *X264, *audio, out)
    p = probe(out)
    print(f"{out}  {p['w']}x{p['h']}  {p['dur']:.1f}s  {out.stat().st_size / 1e6:.1f} MB")


def cmd_loop(a):
    """GIF or clip -> muted looping .webm + .mp4 + .jpg poster for the website."""
    outs = [target(a.src, f"{a.out}{e}", a.force) for e in (".webm", ".mp4", ".jpg")]
    vf = f"scale='min({a.width},iw)':-2:flags=lanczos,scale=trunc(iw/2)*2:trunc(ih/2)*2"
    ffmpeg("-i", a.src, "-an", "-vf", vf, "-c:v", "libvpx-vp9", "-crf", "36", "-b:v", "0", "-row-mt", "1",
           "-pix_fmt", "yuv420p", "-map_metadata", "-1", outs[0])
    ffmpeg("-i", a.src, "-an", "-vf", vf, *X264, "-crf", "26", outs[1])
    ffmpeg("-i", outs[1], "-frames:v", "1", "-q:v", "3", "-map_metadata", "-1", outs[2])
    before = Path(a.src).stat().st_size / 1e6
    print(f"original {before:.1f} MB -> " + ", ".join(f"{o.name} {o.stat().st_size / 1e6:.2f} MB" for o in outs))


def cmd_clip(a):
    """Cut a section out of a video, with the sound evened out."""
    pre = ["-ss", a.start] + (["-to", a.end] if a.end else [])
    encode(a.src, target(a.src, a.out, a.force), [], pre, level_audio=True)


SHAPES = {"vertical": (1080, 1920), "square": (1080, 1080), "portrait": (1080, 1350), "wide": (1920, 1080)}


def cmd_social(a):
    """Reframe for Instagram, LinkedIn or YouTube."""
    w, h = SHAPES[a.shape]
    if a.fit:
        vf = [f"scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos",
              f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0x0f2d22"]
    else:
        fx, fy = a.focus
        vf = [f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={w}:{h}:(iw-ow)*{fx}:(ih-oh)*{fy}"]
    encode(a.src, target(a.src, a.out, a.force), vf + ["setsar=1"], level_audio=True)


def cmd_captions(a):
    """Burn an .srt or .vtt into a video, large enough to read on a phone."""
    if not Path(a.subs).exists():
        die(f"{a.subs} not found")
    p = probe(a.src)
    with tempfile.TemporaryDirectory() as t:
        # libass scales styles to a 288-high canvas, so derive the size from the real frame.
        srt, ass = Path(t) / "s.srt", Path(t) / "s.ass"
        ffmpeg("-i", a.subs, srt)
        ffmpeg("-i", srt, ass)
        size = round(min(p["w"] * 0.052, p["h"] * 0.06))
        body = ass.read_text(encoding="utf-8")
        body = re.sub(r"PlayResX:.*", f"PlayResX: {p['w']}", body)
        body = re.sub(r"PlayResY:.*", f"PlayResY: {p['h']}", body)
        style = (f"Style: Default,DejaVu Sans,{size},&H00FFFFFF,&H00FFFFFF,&H90000000,&H90000000,-1,0,0,0,100,100,0,0,3,"
                 f"{max(4, size // 5)},0,2,{p['w'] // 14},{p['w'] // 14},{p['h'] // 14},1")
        body = re.sub(r"Style: Default.*", style, body)
        ass.write_text(body, encoding="utf-8")
        encode(a.src, target(a.src, a.out, a.force), [f"ass={ass}"])


# ---------------------------------------------------------------- privacy and site checks

LOCATION = ["GPSLatitude", "GPSLongitude", "GPSPosition", "GPSCoordinates", "LocationISO6709", "GPSLatitudeRef",
            "LocationShownGPSLatitude", "Sub-location", "LocationName"]
PERSONAL = ["SerialNumber", "InternalSerialNumber", "LensSerialNumber", "CameraOwnerName", "OwnerName", "Artist", "By-line"]


def scan(paths):
    """Return ({file: location tags}, {file: personal tags})."""
    import json
    if not shutil.which("exiftool"):
        die("exiftool is missing; run tools/setup.sh")
    files = []
    for p in map(Path, paths):
        if not p.exists():
            die(f"{p} not found")
        files += [p] if p.is_file() else [f for f in p.rglob("*") if f.is_file() and ".git" not in f.parts and "_site" not in f.parts]
    files = [f for f in files if f.suffix.lower() in IMAGES | VIDEOS | {".pdf"}]
    loc, per = {}, {}
    if files:
        r = subprocess.run(["exiftool", "-j", "-q", "-m", "-ee", *[f"-{t}" for t in LOCATION + PERSONAL], "-@", "-"],
                           input="\n".join(str(f.resolve()) for f in files), capture_output=True, text=True)
        rows = json.loads(r.stdout or "[]")
        if len(rows) != len(files):
            die(f"only {len(rows)} of {len(files)} files could be read:\n{r.stderr[-500:]}")
        for row in rows:
            f = Path(row.pop("SourceFile"))
            for tags, dest in ((LOCATION, loc), (PERSONAL, per)):
                hit = [t for t in row if t in tags and str(row[t]).strip()]
                if hit:
                    dest[f] = hit
    return len(files), loc, per


def cmd_privacy(a):
    """Find hidden locations and names in photos, videos and PDFs. --fix removes them."""
    n, loc, per = scan(a.paths)
    for f, tags in loc.items():
        print(f"LOCATION  {f}  ({', '.join(tags)})")  # tag names only: never print the coordinates
    for f, tags in per.items():
        print(f"personal  {f}  ({', '.join(tags)})")
    if a.fix:
        for f in sorted(set(loc) | set(per)):
            if f.suffix.lower() in VIDEOS:
                tmp = f.with_name(f".clean{f.suffix}")
                ffmpeg("-i", f, "-map", "0:v", "-map", "0:a?", "-c", "copy", "-map_metadata", "-1", tmp)
                tmp.replace(f)
            elif f.suffix.lower() == ".pdf":
                print(f"skipped   {f}: export the PDF again without the metadata")
            else:
                subprocess.run(["exiftool", "-q", "-m", "-overwrite_original", "-all=", "-tagsfromfile", "@",
                                "-Orientation", "-ICC_Profile", str(f)], check=True)
        n, loc, per = scan(a.paths)
        print("after cleaning:")
    print(f"{n} files checked: {len(loc)} with a location, {len(per)} with personal details")
    if loc:
        sys.exit(1)


def cmd_check(a):
    """Build the site and check it is safe to publish."""
    bad = []
    with tempfile.TemporaryDirectory() as t:
        site = Path(t) / "site"
        if not shutil.which("jekyll"):
            die("jekyll is missing; run tools/setup.sh --site")
        r = subprocess.run(["jekyll", "build", "--safe", "--source", str(ROOT), "--destination", str(site)],
                           cwd=t, capture_output=True, text=True)
        if r.returncode:
            die("the site does not build:\n" + (r.stdout + r.stderr)[-1500:])
        pages = sorted(site.rglob("*.html"))
        for p in pages:
            s, name = p.read_text(errors="replace"), p.relative_to(site)
            for i, m in enumerate(re.finditer(r"<script\b([^>]*)>(.*?)</script>", s, re.S | re.I)):
                if "src=" in m[1] or "json" in m[1] or not m[2].strip():
                    continue
                js = Path(t) / "x.js"
                js.write_text(m[2])
                c = subprocess.run(["node", "--check", str(js)], capture_output=True, text=True)
                if c.returncode:
                    bad.append(f"{name}: script {i + 1} is broken: {c.stderr.strip().splitlines()[-3:]}")
            if name.parts[:2] == ("news", "cards") and re.search(r'http-equiv="?refresh', s, re.I):
                bad.append(f"{name}: share page has a refresh tag, which breaks LinkedIn previews")
            body = re.sub(r"<!--.*?-->", "", s, flags=re.S)
            for m in re.finditer(r"""(?:src|href|poster|content)=["']?([^"'\s>]+)""", body):
                u = html.unescape(m[1]).split("#")[0].split("?")[0]
                u = re.sub(r"^https?://(www\.)?found-project\.org", "", u) or "/"
                if not u.startswith("/") or u.startswith("//") or "${" in u or "+" in u:
                    continue
                f = site / urllib.parse.unquote(u).lstrip("/")
                if not (f.is_file() or (f / "index.html").is_file() or f.with_name(f.name + ".html").is_file()):
                    bad.append(f"{name}: missing {u}")
    n, loc, _ = scan([ROOT])
    bad += [f"{f.relative_to(ROOT)}: carries a hidden location ({', '.join(t)})" for f, t in loc.items()]
    for b in dict.fromkeys(bad):
        print("PROBLEM ", b)
    print(f"{len(pages)} pages and {n} media files checked, {len(set(bad))} problem(s)")
    sys.exit(bool(bad))


# ---------------------------------------------------------------- command line

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True, metavar="command")

    def add(name, fn, text, out="output file"):
        p = sub.add_parser(name, help=text, description=text)
        p.set_defaults(fn=fn)
        if out:
            p.add_argument("src", help="original file")
            p.add_argument("out", help=out)
            p.add_argument("--force", action="store_true", help="replace the output if it exists")
        return p

    focus = dict(type=pair, metavar="X,Y", help="what to keep when cropping, 0-1: 0.5,0.2 is centre top")
    box = dict(type=lambda t: pair(t, n=4, kind=int), action="append", metavar="X,Y,W,H", help="area in pixels; repeatable")

    p = add("web", cmd_web, "photo: light copy for the website")
    p.add_argument("--width", type=int, default=1600); p.add_argument("--max-kb", type=int, default=350)
    p = add("card", cmd_card, "photo: 1200x630 News card and link preview")
    p.add_argument("--focus", default=(0.5, 0.5), **focus)
    p.add_argument("--fit", action="store_true", help="show the whole picture on FOUND green")
    p.add_argument("--logo", action="store_true", help="add the white FOUND logo bottom right")
    p = add("portrait", cmd_portrait, "photo: 600x600 Team portrait, centred on the face")
    p.add_argument("--focus", **focus); p.add_argument("--room", type=float, default=2.4, help="space around the face")
    p = add("logo", cmd_logo, "photo: trim a partner logo and suggest its size")
    p.add_argument("--height", type=int, default=160)
    p = add("enhance", cmd_enhance, "photo: clean, sharpen or upscale a soft photo")
    p.add_argument("--upscale", action="store_true", help="4x larger, for small photos")
    p.add_argument("--denoise", type=int, default=3); p.add_argument("--light", action="store_true", help="lift shadows gently")
    p.add_argument("--width", type=int, help="final width")
    p = add("hide", cmd_hide, "photo: hide faces, coordinates or names")
    p.add_argument("--faces", action="store_true"); p.add_argument("--box", **box)
    p.add_argument("--score", type=float, default=0.55, help="lower finds more faces")
    p = add("video-hide", cmd_video_hide, "video: cover a fixed area, e.g. coordinates on a screen")
    p.add_argument("--box", required=True, **box)
    p.add_argument("--start", type=float, default=0, help="seconds"); p.add_argument("--end", type=float, help="seconds")
    p = add("loop", cmd_loop, "video: GIF or clip to a light looping video", "name without extension")
    p.add_argument("--width", type=int, default=960)
    p = add("clip", cmd_clip, "video: cut a section")
    p.add_argument("--start", default="0", help="seconds or mm:ss"); p.add_argument("--end")
    p = add("social", cmd_social, "video: reframe for social media")
    p.add_argument("--shape", choices=SHAPES, default="vertical"); p.add_argument("--focus", default=(0.5, 0.5), **focus)
    p.add_argument("--fit", action="store_true", help="keep the whole frame, on FOUND green")
    p = add("captions", cmd_captions, "video: burn in EN or ES subtitles")
    p.add_argument("--subs", required=True, help=".srt or .vtt file")
    p = add("privacy", cmd_privacy, "safety: find hidden locations and names in files", out=None)
    p.add_argument("paths", nargs="+"); p.add_argument("--fix", action="store_true", help="remove them, in place")
    add("check", cmd_check, "safety: build the site and check it before publishing", out=None)

    a = ap.parse_args()
    if getattr(a, "src", None) and not Path(a.src).is_file():
        die(f"{a.src} not found")
    a.fn(a)


if __name__ == "__main__":
    main()
