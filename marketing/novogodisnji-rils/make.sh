#!/bin/bash
# Ceo film: kadrovi, muzika i zvuk, naslovna, gotov mp4. Na 4 jezgra traje oko sat vremena.
# Prekinut render nastavlja gde je stao. Kad se promeni jedna scena, obriši njene kadrove (npr. out/full/s2_*.png) i pokreni ponovo.
set -euo pipefail
cd "$(dirname "$0")"
. venv/bin/activate
SKIP=1 ./src/batch.sh out/full 100 8 "${1:-4}"
python src/score.py snd/stems
python src/mix.py snd/stems snd/mix.wav
python src/post.py out/full snd/mix.wav out/rils.mp4
python src/cover.py out/naslovna-sirova.png 20
python src/post.py --still out/naslovna-sirova.png out/naslovna.png 12
