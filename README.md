# news-image-64-lele

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Jlele12/news-image-64-lele/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Jlele12/news-image-64-lele/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A dark-theme infographic that sums up the world's news of Sunday 6 December 2026 in one image: six story cards (US F-16 down near Hormuz; China tunnel fire kills 26; Russian missiles hit Poland; US firing-squad execution; Bitcoin slumps to $43K; India redraws parliament), each with a region tag, headline, short body copy and a simple drawn icon.

## Run it

```sh
python3 main.py
```

`main.py` copies the repository's `entry.png` to `/output/entry.png` with nothing but the standard library, mode 0644, byte-identical on every run. `entry.png` was drawn deterministically by `draw_news64.py` (Pillow: 2048x2048 canvas downscaled to 1024x1024 with LANCZOS, no randomness, no clock, no network).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
