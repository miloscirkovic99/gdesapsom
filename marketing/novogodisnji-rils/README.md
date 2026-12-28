# Novogodišnje odluke jednog psa

Izvor novogodišnjeg rilsa za Instagram i TikTok: 1080×1920, 25,7 sekundi, stop-motion kolaž od papira.
Papir, pas i svetla su modelovani u Blenderu iz Pythona, a boje i logo su iz portala.

## Kako se pravi

```bash
apt-get install ffmpeg fluidsynth musescore-general-soundfont   # i Python 3.13
./setup.sh   # paketi, fontovi, teksture, logo
./make.sh    # kadrovi, zvuk, naslovna i out/rils.mp4 (oko sat vremena na 4 jezgra)
```

Za brzu probu jednog kadra u manjoj rezoluciji:

```bash
. venv/bin/activate
python src/go.py s2 30 40 6 out/proba   # scena, kadrovi, veličina u %, uzorci, folder
```

## Gde se šta menja

Film ide 12 kadrova u sekundi, a svaki kadar se u videu drži dva puta (24 fps).

| Fajl | Scena | Kadrova |
| --- | --- | --- |
| `src/s0.py` | naslov | 24 |
| `src/s1.py` | „Neću dirati jelku.“ | 48 |
| `src/s2.py` | „Neću žicati za stolom.“ | 48 |
| `src/s3.py` | „Neću spavati u krevetu.“ | 48 |
| `src/s4.py` | šetnja, „Mi znamo gde.“ | 64 |
| `src/s5.py` | čestitka, logo i adresa sajta | 76 |

- Likovi i rekviziti su u `src/cast.py`, a papir, slova, kamera i svetlo u `src/paperlib.py`.
- Muzika je u `src/score.py`, zvučni efekti u `src/foley.py`, a njihov raspored po kadrovima u `src/mix.py`.
- Tekst se menja u fajlu scene. Posle izmene obriši kadrove te scene iz `out/full` i ponovo pokreni `./make.sh`.
- Ako se promeni broj kadrova u sceni, treba pomeriti i zvuk u `src/score.py` i `src/mix.py`.

## Prava

- Muzika je nov aranžman dve melodije iz javnog vlasništva: „Ples šećerne vile“ (Čajkovski, 1892) i „Jingle Bells“ (Pierpont, 1857).
- Instrumenti su iz zvučne banke MuseScore General (MIT licenca), a zvučni efekti su sintetizovani u kodu.
- Fontovi Bricolage Grotesque i Caveat Brush su pod SIL Open Font licencom.
