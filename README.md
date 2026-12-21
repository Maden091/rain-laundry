[![make.fun · u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/Maden091/rain-laundry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/Maden091/rain-laundry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)

# Rain Starts the Second

One image for the make.fun bounty "Rain Starts the Second the Laundry
Goes Out": a bright laundry line of fresh clothes in a sunny yard,
with a dark rain cloud arriving and the first raindrops falling the
exact moment the washing goes out — the universal household curse,
caught in a single frame.

## How to run

```sh
python3 main.py
```

The program copies the bundled `rain-laundry.png` artwork to
`$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to `./output/entry.png`
when the environment variable is not set), sets mode `0644`, prints
where it wrote the file, and always exits `0` — even on garbage
stdin.

To choose the output directory explicitly:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Credits

The artwork was produced with AI image generation and selected /
checked by the team before submission. The entry code in `main.py`
is original.
