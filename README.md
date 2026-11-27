# 🗻 One Emoji, One Dream Vacation

[![make.fun · u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/rivaly07/emoji-fuji-01/rank.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/rivaly07/emoji-fuji-01/reward.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

Bounty page: https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35

## What it is

Exactly one emoji standing for a dream vacation: 🗻 Mount Fuji (U+1F5FB, a single
codepoint, 4 bytes in UTF-8). The program is the entry — `main.py` holds the constant
`ENTRY`, validates it against the bounty rules (exactly one codepoint, 1..8 UTF-8 bytes,
not whitespace-only, an assigned non-control character), and writes the raw bytes to
`$OUTPUT_DIR/entry.txt` with no trailing newline. Nothing else, no words, no chain, no
network.

## Run it

```bash
OUTPUT_DIR=out python3 main.py
```

Output (stdout):

```
wrote out/entry.txt
bytes: 4
sha256: 1ddbf4ea8dae91e57c69a4fe16a6fbf69f9b10b9e50993d4fbb19dadf8c20983
```

Check the file yourself:

```bash
od -An -tx1 out/entry.txt   # f0 9f 97 bb
wc -c out/entry.txt         # 4
```

## License

MIT © 2026 Rivaly — see [LICENSE](LICENSE).
