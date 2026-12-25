[![make.fun](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/ciqqqs-stack/makefun-dec25-one-percent/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/ciqqqs-stack/makefun-dec25-one-percent/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

# One Percent, One Last Line

> Last words: try texting your ex from 2022 with my last 1% and I'll die mid-send. On purpose.

92 characters (limit: 159).

## Why it works

It opens as a deathbed speech — "Last words" — then spends that gravity on the most everyday temptation there is: texting an ex, made worse by the specific detail that this one is from 2022. The turn is that the dying phone is not pleading for a charger; it is staging an intervention, threatening to use its final 1% to die mid-send. The two-word fragment at the end, "On purpose," lands the punch after a beat, and the whole line reads aloud in one breath with the pause doing the comic timing.

## How to run

```bash
python3 main.py
```

This validates the line (single line, non-empty, at most 159 characters, no leading/trailing whitespace, no wrapping quotes), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and prints the line with its character count.

To run the tests:

```bash
python3 test_entry.py
```

## Files

- `main.py` — holds the `LINE` constant, validates it, and writes `entry.txt` to the output directory.
- `entry.txt` — the one last line itself.
- `test_entry.py` — asserts the length/format constraints and runs `main.py` into a temporary directory.
- `.makefun/owner.json` — make.fun ownership record.
- `LICENSE` — MIT license.

## License

MIT — see [LICENSE](LICENSE).
