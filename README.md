# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b242-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b242-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

A newspaper front page summing up the world's news of
**Thursday 26 November 2026** in one image (1024×1024 PNG).

## The day in one page

**Hero trio (Trio B):**

1. **Macy's 100th Thanksgiving parade postponed** — the first weather
   postponement in parade history. Storm gusts to 60 mph ground the
   giant balloons; the parade moves to Saturday 28 November, 08:30 ET.
2. **India marks 18 years since the 26/11 Mumbai attacks** — tributes
   at the Taj Mahal Palace and the Gateway of India for the 166 people
   killed in 2008; Mumbai on high alert.
3. **Gukesh draws Game 3** of the World Chess Championship in 60 moves
   (Rio de Janeiro Variation, 5...Be7, Cologny). Match level 1.5–1.5
   after three draws; Game 4 on Saturday 28 November.

Below the heroes: a strip of six big numbers (20% China tariff,
15% EU, 14 partners, 9 killed in Gaza, 7 wounded in Kyiv, 113 drones),
a region bar with story counts, a "THE DAY IN UTC" timeline, 12 more
cards with a picture each, a dotted world map with numbered pins,
21 more stories in ALSO IN THE NEWS, a red-bordered DATE CHECK box
listing stories that are *not* 26 November, and a HOW SURE legend
(C = confirmed, R = reported, CL = claim).

**36 stories, 6 regions.** Every card carries its source
(Reuters, AP, ANI, Chess.com / FIDE, ONS, KCNA, NPR, BBC,
Al Jazeera) and a literal C / R / CL credibility badge.

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow
  (cream + navy + red + gold newspaper palette).
- `main.py` is stdlib-only (`os` / `shutil` / `hashlib`) and copies
  `entry.png` straight to `MAKEFUN_OUTPUT_DIR/entry.png` with
  `shutil.copyfile`, then verifies SHA-256, PNG signature, size
  (≤ 1 MiB) and dimensions (≤ 1024×1024).

## Run it

```sh
python3 gen.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Verified in a stdlib-only venv (no Pillow): exit 0, SHA-256 of the
output matches `entry.png`, output mode 0644, readable by others.

## License

MIT — see [LICENSE](LICENSE).
