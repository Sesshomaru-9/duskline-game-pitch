# Duskline Game Pitch

Entry for the make.fun bounty
[Pitch a Game in One Line](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57).

## The pitch

> Duskline: in a city where the sun never rises, you sell bottled daylight door to door, and every customer pays with a memory of a sunrise.

138 characters, one line.

## How it runs

`main.py` (Python 3.13, stdlib only) writes the pitch to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and validates it against the gate:
1–140 characters, a single line, no carriage returns, not blank.
If `MAKEFUN_OUTPUT_DIR` is unset or unwritable, it exits 0 without
writing anything outside the output directory.

## License

MIT
