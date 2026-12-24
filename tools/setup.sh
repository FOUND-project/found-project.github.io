#!/usr/bin/env bash
# Installs what tools/found.py needs. Safe to run again: it skips what is there.
set -euo pipefail
export NO_PROXY=localhost,127.0.0.1   # PyPI stalls in the cloud sandbox otherwise
need=()
command -v ffmpeg   >/dev/null || need+=(ffmpeg)
command -v exiftool >/dev/null || need+=(libimage-exiftool-perl)
if [ ${#need[@]} -gt 0 ]; then
  apt-get update -q >/dev/null 2>&1 || true
  apt-get install -y -q "${need[@]}" >/dev/null
fi
python3 -c 'import cv2, PIL, numpy; assert cv2.__version__ < "5"; cv2.dnn_superres' 2>/dev/null ||
  python3 -m pip install -q --break-system-packages --root-user-action=ignore \
    'opencv-contrib-python-headless<5' pillow numpy   # OpenCV 5 cannot load the upscaler
if [ "${1:-}" = "--site" ] && ! command -v jekyll >/dev/null; then
  gem install --no-document jekyll:3.10.0 jekyll-paginate jekyll-sitemap jekyll-gist \
    jekyll-feed jekyll-redirect-from jekyll-include-cache kramdown-parser-gfm webrick
fi
echo "FOUND tools ready"
