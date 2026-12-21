# ClearedMySaturday

[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/nonicon/ClearedMySaturday/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/nonicon/ClearedMySaturday/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

A tiny Python program that writes one short text message reply from a dad
to his kid into `entry.txt` in the output directory (`OUTPUT_DIR`, or
`/output` by default).

The reply is a single punchy line under the 160-character cap: blunt
unsolicited advice, misplaced confidence from two tutorial videos, a
newly purchased stud finder, and a Saturday already cleared for a repair
nobody asked him to make.

## Run

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no network access and no third-party packages.

## License

MIT. See `LICENSE`.
