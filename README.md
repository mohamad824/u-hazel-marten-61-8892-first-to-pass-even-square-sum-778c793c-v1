[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/mohamad824/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c-v1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/mohamad824/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c-v1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

# Even Square Sum

Reads the single `<id>.in` file from `/input` — one line of 1 to 500,000
integers, each up to 1,000 digits, negatives allowed — and writes the sum of
the squares of the even integers (0 and -2 count as even; no even integers
means the answer is 0), followed by a newline, to `/output/<id>.out`.
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override the directories for
local testing only.

`main.py` is pure Python standard library. Only the last decimal digit
decides parity, and ASCII digit bytes share the parity of the digit itself,
so odd tokens are skipped with a single byte test and `int()` runs only on
even tokens. Squares use exact big-integer arithmetic, so 1,000-digit
values are handled precisely and fast: a 500,000-token input finishes in a
fraction of a second including interpreter startup.
