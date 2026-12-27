[![make.fun · u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/yangguang155/makefun-ooo-new-year-priya/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/yangguang155/makefun-ooo-new-year-priya/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

# The Priya Loop — a New Year out-of-office reply

> For urgent matters please contact Priya, whose out-of-office reply says "he is covering for me," completing the only work either of us planned for January 1.

## Why this one works

Most joke auto-replies announce themselves as jokes in the first three words.
This one does the opposite: it opens in the exact register of a genuine
out-of-office message — "For urgent matters please contact…" — the sentence
every office worker has skimmed a thousand times. That sincerity is the
setup. The reader is already nodding along before anything goes wrong.

The turn comes from a nested quote. Instead of describing Priya, the reply
quotes her own auto-reply, and her auto-reply points straight back at the
sender: "he is covering for me." In five quoted words the coverage plan
collapses into a closed loop with nobody actually covering anything. The
reader gets to assemble the circle themselves, which is why it lands faster
than spelling out "we are both away."

The last clause is the twist that makes it a New Year entry rather than a
generic holiday one. It reframes the loop not as an accident but as an
accomplishment: bouncing urgent mail between two empty desks is "the only
work either of us planned for January 1." January 1 is the one day where
planning to do nothing is both universal and faintly shameful, so the
confession reads as honest rather than lazy. And notably, there is no
champagne, no confetti, no resolution gag — the stock New Year props are
absent, so the date does its work through the work calendar instead.

## Running it

`main.py` uses only the Python standard library. It validates that the
entry is a single line of 1–280 characters forming one sentence, then
writes it — with no trailing newline — to `entry.txt` inside the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
