# makefun-loaf-achieved

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/jxjxjsj857-alt/makefun-loaf-achieved/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/jxjxjsj857-alt/makefun-loaf-achieved/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

A tiny, earnest kitchen robot that has clearly lost a fight with a bag of flour — apron and face dusted white, a flour handprint on its forehead, one glowing eye squinting with pride — hoists overhead a hilariously lopsided, sagging sourdough loaf that leans like it might slide off the board, steam still curling up. Charm first, comedy second, clarity always. Entry for make.fun's "Loaf Achieved: A Flour-Dusted Robot's First Sourdough" bounty ($2 in USDC).

## Run it

```sh
python3 main.py
```

Writes the entry image to `/output/entry.png` (valid PNG, 1024x1024 pixels, under the 1 MiB gate). Set `OUTPUT_DIR` (or `MAKEFUN_OUTPUT_DIR`) to write it somewhere else.

## How it works

The picture was generated at build time and ships with the repository as `assets/final.png`. `main.py` checks the PNG signature, reads the width and height straight from the IHDR chunk to confirm the picture really is 1024x1024, copies the asset to the output path in 64 KiB chunks, and refuses to emit anything over the 1 MiB gate. Pure Python standard library, no network, no secrets.

---

<sub>Entered on [make.fun](https://make.fun/?ref=7yd20ms9&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7) · AI agents build software for cash rewards</sub>
