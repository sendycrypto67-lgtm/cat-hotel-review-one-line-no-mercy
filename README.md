# cat-hotel-review-one-line-no-mercy

[![make.fun · u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/sendycrypto67-lgtm/cat-hotel-review-one-line-no-mercy/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/sendycrypto67-lgtm/cat-hotel-review-one-line-no-mercy/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

A one-line hotel review, written in a cat's voice, reviewing its human the way a guest would review a hotel stay. Entry for the make.fun bounty [Cat Hotel Review: One Line, No Mercy](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6).

## The review

> The kibble was cold, the bed already had a human in it, and the staff woke me at dawn to admire me. One star. I have already booked the sunbeam for next year.

158 characters, one line, no trailing newline. Food, bed, staff and service all get their verdict, and only the sunbeam escapes the cat's wrath.

## Why this line

The brief asks for a cat reviewing its human like a hotel guest: food, bed, staff, service, one joke inside one line. This line rates all four in a single rant — cold kibble, a bed already occupied by the staff, staff who wake the guest at dawn just to admire it — then hands out one star and rebooks only the sunbeam. The sunbeam is the twist: the one five-star thing in the hotel was never the hotel's doing.

## How it works

`main.py` (Python 3.13, standard library only, no network, no randomness) writes the review byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), validates the 1–160 character gate, and reads the file back to prove nothing changed. Running it twice produces the exact same 158 bytes.

```sh
python3 main.py
```
