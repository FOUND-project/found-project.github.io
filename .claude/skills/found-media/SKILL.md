---
name: found-media
description: Edit photos and videos for FOUND, and check files are safe to publish. Use whenever the owner sends or mentions a photo, GIF, logo or video for the website, news cards, team page or social media; asks to crop, enhance, upscale, blur, hide faces or coordinates, trim, caption or subtitle; or before anything new is published.
---

# FOUND media toolkit

Run `bash tools/setup.sh` once per session (add `--site` for the site check), then
`python3 tools/found.py <command> --help` for the options.

| The owner wants | Command |
|---|---|
| A photo on the website | `web photo.jpg images/web/name.jpg` |
| A News card or link preview (1200x630) | `card photo.jpg out.jpg` (`--fit` for posters and book pages, `--logo`) |
| A Team portrait | `portrait photo.jpg images/team/first-last.jpg` |
| A partner logo | `logo file.png images/logos/partners/name.png` |
| A soft or tiny photo made usable | `enhance photo.jpg out.jpg --upscale` |
| Faces, coordinates or names hidden | `hide photo.jpg out.jpg --faces --box x,y,w,h` |
| The same on a screen recording | `video-hide in.mp4 out.mp4 --box x,y,w,h` |
| A GIF or clip looping on a page | `loop in.gif images/name` (makes .webm, .mp4, .jpg) |
| Part of a video | `clip in.mp4 out.mp4 --start 1:05 --end 1:40` |
| Instagram, LinkedIn, YouTube | `social in.mp4 out.mp4 --shape vertical` (`--fit` keeps the whole frame) |
| Subtitles, EN or ES | `captions in.mp4 out.mp4 --subs es.srt` |
| Hidden GPS and names found or removed | `privacy path` (`--fix` edits in place) |
| A safety check before merging | `check` |

## Rules

1. **Look at every result before publishing it.** Open the image, or frames from the video.
2. **Run `privacy` on every file the owner sends**, before it is committed. The repository
   is public and keeps old versions, so a location committed once stays readable. If one is
   found, say so, but never repeat the coordinates.
3. **Text on screen is not metadata.** `privacy` cannot see coordinates, plates or names
   that are visible in the picture. Look for them and cover them with `--box`.
4. **Photos of disappeared people** on shirts, placards and banners are detected as faces.
   Families often carry them to be seen: ask before hiding them, and check that `portrait`
   chose the person, not the photo they wear.
5. Face detection misses turned, covered and distant faces. If someone's safety depends on
   it, cover each face with `--box` too.
6. `enhance` is for clarity. Never use it, or anything else, to change how a person looks.
7. Never commit the owner's originals next to the exports.

## Growing the toolkit

When a job here needs a one-off script twice, add it to `tools/found.py` as a command, test
it on real FOUND material, and add a row to the table above.
