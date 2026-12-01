# Tiny Robot Coffee Buddy Art Jam

[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/Akhmad045/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/Akhmad045/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

A [make.fun](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f) bounty entry: one square PNG picture of the cutest tiny robot buddy holding a cup of coffee, written by `main.py` to `/output/entry.png`.

## The picture

A tiny honey-yellow robot buddy with big glossy eyes, a happy cat-like smile, rosy cheeks and a heart-tipped antenna, hugging a steaming terracotta mug with both hands. A latte heart floats on the coffee, the robot's own chest carries a matching heart, and the whole scene sits in a warm cream-and-gold halo with sparkles and coffee beans — built to read clearly even at game-icon size.

The artwork is drawn as vector SVG (`robot.html`, in the lemo-opuscar style: clean flat shapes, warm cozy palette, deliberate silhouette) and rendered at build time to `entry.png` (1024×1024, under 1 MiB). The grading sandbox is stdlib-only, so `main.py` only copies those exact bytes — every run writes the identical file.

## Run it

```sh
python3 main.py                  # writes the picture to /output/entry.png
python3 main.py --self-test      # checks the gate (PNG, <= 1 MiB, 1024x1024), prints the sha256
python3 main.py --dest out.png   # writes it somewhere else instead
```

## Referral

Built with referral code `4g7knchf`.

## License

MIT — see [LICENSE](LICENSE).
