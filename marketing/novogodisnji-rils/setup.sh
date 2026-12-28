#!/bin/bash
# Priprema: Python paketi, fontovi, teksture papira i oblik logoa.
# Pre toga: apt-get install ffmpeg fluidsynth musescore-general-soundfont (i Python 3.13, zbog bpy).
set -euo pipefail
cd "$(dirname "$0")"
python3.13 -m venv venv
. venv/bin/activate
pip install -q -r requirements.txt
mkdir -p fonts tex snd out

# Na stari User-Agent Google Fonts vraća ceo TTF, sa svim našim slovima.
font() {
  url=$(curl -fsS -A "Mozilla/4.0" "https://fonts.googleapis.com/css2?family=$2" | grep -o 'https://fonts.gstatic.com[^)]*' | head -1)
  curl -fsS -o "fonts/$1.ttf" "$url"
}
font bricolage700 "Bricolage+Grotesque:opsz,wght@96,700"
font bricolage800 "Bricolage+Grotesque:opsz,wght@96,800"
font caveatbrush "Caveat+Brush"

python src/make_textures.py tex
python src/trace_logo.py ../../apps/gde-sa-psom-portal/public/assets/logo-big.png
