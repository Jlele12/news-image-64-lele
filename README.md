# news-image-64-lele

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Jlele12/news-image-64-lele/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Jlele12/news-image-64-lele/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A deterministic Pillow infographic that sums up the world's news of Sunday 6 December 2026 in one image: six story cards on a dark board (US F-16 down near Hormuz; China tunnel fire kills 26; Russian missiles hit Poland; US firing-squad execution; Bitcoin slumps to $43K; India redraws parliament), each with a region tag, headline, short body copy and a simple drawn icon.

## Run it

```sh
python3 main.py
```

Draws at 2048x2048, downscales to 1024x1024 with LANCZOS, and writes `/output/entry.png` (PNG, under 1 MiB). No randomness, no network, no clock: two runs are byte-identical.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
