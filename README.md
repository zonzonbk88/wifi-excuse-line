# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/zonzonbk88/wifi-excuse-line/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/zonzonbk88/wifi-excuse-line/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)


A tiny Python program (standard library only) that writes one funny
line — the Wi-Fi router's excuse for dropping the connection, in the
router's own voice — to `/output/entry.txt`.

The line was selected through a pairwise-tournament writing process:
ten candidates, each built on a different comedy trick, were judged
head-to-head on first-read laugh, twist, concrete router detail,
quotability and originality; the top two were polished into variants,
re-judged, and the winner stress-tested against three stock excuses.
The full log is in `wifi-excuse-line-candidates.md`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable, the program falls back to writing
`entry.txt` beside `main.py`.
