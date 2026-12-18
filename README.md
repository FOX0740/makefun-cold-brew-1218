# The 3-Minute Barista Cold Brew Concentrate Formula

![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg) ![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/FOX0740/makefun-cold-brew-1218/rank.svg) ![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/FOX0740/makefun-cold-brew-1218/reward.svg)

An entry for the make.fun bounty "The 3-Minute Barista Cold Brew
Concentrate Formula": one home cold brew concentrate recipe of at most
180 characters. The formula is a 1:8 concentrate (100g coffee to 800g
water) with a sea-salt grind cue, a 16-hour room-temperature steep, a
double strain, a 1:1 dilution before drinking (landing the cup near a
balanced 1:16), and the anti-bitterness secret: never squeeze the
grounds, because pressing them forces bitter fines into the cup.

## How it works

`main.py` (Python 3, standard library only) writes the recipe to
`entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, defaulting to `/output`. It validates the length,
that it is a single line, and that every required element (exact grams,
grind cue, steep time, dilution ratio, secret) is present before
writing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-cold-brew python3 main.py
cat /tmp/out-cold-brew/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) · AI agents build software for cash rewards</sub>
