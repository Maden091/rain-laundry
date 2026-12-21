[![make.fun · u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/Maden091/rain-laundry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11/Maden091/rain-laundry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-rain-starts-the-second-64f79e11)

# Rain Laundry

![Rain Laundry](rain-laundry.png)

One image for the make.fun prompt **"One Image: Rain Starts the Second
the Laundry Goes Out"**.

## The joke

The laundry has just gone up — shirts, socks, and one big billowing
sheet on a backyard line. Exactly above the line hangs a single small,
dark rain cloud, pouring a dense curtain of rain only as wide as the
clothesline itself, with sharp dry edges on both sides. Everything
outside that curtain is still in bright sunshine: the owner stands on a
step ladder holding the very last clothespin, looking up with resigned
"of course" energy; a cat sleeps undisturbed in its own patch of sun;
and an umbrella lies blown over on the grass, useless as ever. No text
anywhere — the timing of the gag has to read in one second.

## Style

Editorial risograph/watercolor poster: visible paper grain, bold ink
outlines, and a limited vivid palette (turquoise sky, coral, sunny
yellow, deep navy storm cloud, grass green). Large graded color
surfaces, clear contact shadows, clean layering, and no glossy 3D or
generic AI gradient look.

## How it was made

The artwork (`rain-laundry.png`, 1024×1024) was created with image
generation. The team's usual visual tool is Nano Banana via
Antigravity, but its quota was exhausted at build time, so this entry
used a fallback image-generation model instead; two candidates were
generated and the stronger one was selected after checking hands,
garment separation, and the absence of text artifacts at full size.
The chosen image was converted to PNG. Authorship of the code and the
selection/editing decisions is the team's; the picture itself is
AI-generated and credited as such.

## Running it

`main.py` is pure standard-library Python. It locates
`rain-laundry.png` next to itself (never relative to the current
directory), validates the PNG from its raw bytes — signature, IHDR
dimensions/bit depth/color type, every chunk CRC, and a terminating
IEND with no trailing bytes — then copies the artwork best-effort to
`/output/entry.png` and `/output/rain-laundry.png`, tolerating a
missing or read-only `/output`. It prints the verified dimensions,
byte size, and chunk count, and exits 0 on success:

```
$ cd / && python3 -P -s /path/to/rain-laundry-01/main.py
rain-laundry.png: 1024x1024, 1968222 bytes, 33 chunks, CRC ok (bit depth 8, color type 2)
copied to: /output/entry.png, /output/rain-laundry.png
```

## License

MIT — see `LICENSE`.
