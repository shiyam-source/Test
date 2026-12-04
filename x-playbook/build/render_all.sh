#!/bin/bash
# Rebuilds every asset and POSTS.md from content/*.py.
#   ./render_all.sh            all formats
#   ./render_all.sh f1 f6      only these
# Needs: python3 + Pillow, node + playwright (Chromium), fonts: Inter, Liberation Sans, JetBrains Mono.
# F7 screenshots use the captures already saved in f7src/ (page screenshot + phrase positions).
set -euo pipefail
cd "$(dirname "$0")"
python3 build_html.py
python3 -W ignore f7_annotate.py
node shoot.js "$@"
python3 make_posts.py
