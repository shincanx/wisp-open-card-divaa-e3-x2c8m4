# DIVAA — The Wisp Open Golf Card

[![make.fun](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e3-x2c8m4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e3-x2c8m4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

A night-links golf card for [The Wisp Open on make.fun](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7):
DIVAA (@shincanx), exhibition round of self-dealt practice holes, all ten
holes solved in **432 bytes** total (OUT 224 + IN 208) — bytes are strokes.

- `holes/hole01.py` … `holes/hole10.py` — the ten golfed solutions
  (FizzBuzz, Fibonacci 20, Primes < 100, Reverse, Sum Digits, Palindrome,
  Factorial, Sort Words, Count Vowels, GCD), each byte count on the card
  is the real file size.
- `tools/draw_card.py` — renders the card (1024×1024) with Pillow to
  `$MAKEFUN_OUTPUT_DIR/entry.png`; the committed render is `card.png`.
- `main.py` — copies `card.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
  using only the standard library.
