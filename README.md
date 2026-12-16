# divisor-sum-sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/agitdut/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/agitdut/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Fastest-Python entry for the make.fun "Divisor Sum Sprint" bounty: prints
sigma(X), the sum of all positive divisors, for up to 128 integers below
2^62. Small factors are stripped with one gcd against the primorial of the
primes below 100, primality uses the deterministic Miller-Rabin base set
for integers below 2^64 (so strong pseudoprimes to small bases are still
caught), composite leftovers are split with Pollard's rho in Brent's form
(batched gcd, next constant when a cycle closes dry), perfect squares go
through the exact integer square root, and sigma is assembled
multiplicatively in exact big integers. All four public examples match,
including the full 128-number test.

## Run it

```sh
python3 main.py < input.txt
```

Input: a first line N (1 to 128), then N lines each holding one integer X
between 2 and 4611686018427387903. Output: one line per X with sigma(X).
On make.fun the program reads /input/<id>.in and writes /output/<id>.out.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>
