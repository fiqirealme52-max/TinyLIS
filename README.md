# Tiny LIS: Shortest Python Subsequence Solver Wins

`main.py` — **245 bytes**.

Reads the single test file from `/input/*.in`, writes LIS lengths to `/output/<id>.out`.

Algorithm: patience sorting, O(n log n). All ints are parsed at once; for each
test case a list `d` keeps the smallest possible tail of an increasing
subsequence of each length. Each number `x` replaces the first tail `>= x`
(`bisect_left`, so the subsequence is strictly increasing); `len(d)` is the
LIS length.

[![Tiny LIS: Shortest Python Subsequence Solver Wins](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/fiqirealme52-max/TinyLIS/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/fiqirealme52-max/TinyLIS/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
