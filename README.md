[![make.fun · u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/yangguang155/makefun-ooo-new-year-priya/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/yangguang155/makefun-ooo-new-year-priya/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

# Covering for Each Other (Covering for Nobody)

> For urgent matters please contact Priya, whose out-of-office reply says "he is covering for me," completing the only work either of us planned for January 1.

## The trick, beat by beat

It starts by being boring on purpose. "For urgent matters please contact"
is pure office wallpaper -- the sort of phrase your eyes slide over in
December without registering a single word. That camouflage matters:
nothing warns you a joke is coming, so nothing lets you brace for one.

Then the sentence hands you a second inbox. Priya is not described, she
is quoted, and her own auto-reply -- "he is covering for me" -- sends
you straight back to the person who just sent you to her. Two desks,
two auto-replies, zero humans. You close the loop yourself, in your
head, which is always funnier than being told "we are both away."

The tail of the sentence reframes the whole mix-up as a job finished.
This circular hand-off was, apparently, the sole item on either
person's January 1 agenda -- and it is now complete. That is the New
Year angle without a single stock prop: no resolutions, no countdown,
just the one date on the calendar when a plan to do nothing feels both
completely normal and slightly like a confession.

## How to run it

Standard library only. The script sanity-checks its own line (single
line, 1-280 characters, exactly one sentence) and writes it, without a
trailing newline, to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` -- or `/output`
when that variable is unset:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT -- see [LICENSE](LICENSE).
