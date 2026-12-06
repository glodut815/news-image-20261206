# news-image-20261206 — The World Today: Sunday, 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/glodut815/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/glodut815/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the [make.fun bounty "Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206) ($100, no fee).

## The image

A one-page newspaper front page, **"THE WORLD TODAY — Sunday, 6 December 2026"**, summing up the day's world news in **35 verified stories across 7 regions**:

- **Top story** — Isack Hadjar on pole as the Formula 1 season ends in Abu Dhabi.
- **Europe** — Russian drone kills two in Izyum; Euro 2028 qualifying draw in Belfast; Manchester Airport station shuts 29 hours; Northern Cyprus votes; Lyon Festival of Lights; UK awards Quantinuum a quantum contract.
- **Middle East** — Iraq and Syria agree to ease tensions; Eisenkot's deadline to form an Israeli government; Doha Forum day two; EgyptAir resumes Cairo–Aleppo flights; al-Sharaa says 3 million Syrians have returned.
- **Asia — East & Southeast** — China fires a water cannon at a Philippine ship; Bangladesh builds its first military drone plant; Jakarta hosts its first Rallycross World Cup; Manila's Westside Resort opens; ICC witness on Duterte.
- **Africa** — Kenya rains spread to 30 counties; Africa 3x3 Cup ends in Madagascar; Al Ahly play in Togo; Gambia awaits election results.
- **Oceania** — Labour holds two New Zealand seats; a heatwave grips all of Australia.
- **South Asia** — Eight hostages killed at a Pakistan mine; Modi prays at Madurai temple; 64 bonded workers freed in Bengal; DMK lawmaker arrested; Murmu leads the Ambedkar tribute.
- **The Americas** — Salvadoran wins the world equestrian presidency; Mitla Festival of Light opens; Mexicans march for an independent electoral body; seven Brazilian towns repeat mayoral votes; Grêmio meet Palmeiras in the Copa final; USWNT beat Mexico 3–1.

Every story was verified against news first reported on 6 December 2026 (Reuters, BBC, AP, The Hindu, PR Newswire, and others — see the footer of the image).

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered `entry.png` shipped in this repository into the output directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`). No network, no timestamps — two runs write byte-identical files.

`render.py` is the Pillow script that drew `entry.png` (1024×1024, 260,436 bytes) from the verified story list; it is kept in the repo for transparency and is not needed at run time.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```
