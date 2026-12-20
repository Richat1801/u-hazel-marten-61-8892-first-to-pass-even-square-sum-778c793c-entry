# First-to-Pass Even-Square Sum

A Python 3.13 (standard library only) entry for the make.fun first-to-pass bounty: it reads the single input file holding one line of space-separated integers (up to 500,000 of them, up to 1,000 digits each), and writes the exact sum of the squares of the even integers — negatives included, `0` when there are none — using Python's arbitrary-precision integers. Parity is read from each token's last digit so odd integers are never parsed, and repeated even values reuse a memoised square, keeping the largest inputs well inside the time cap.

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)
![entries](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/entries.svg)
![deadline](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/deadline.svg)
