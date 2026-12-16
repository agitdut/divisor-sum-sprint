"""Sum of divisors sigma(X) for up to 128 integers X < 2^62.

Strategy, tuned for the hidden mix (large primes, semiprimes with both
factors above 2^28, smooth numbers, prime powers, perfect squares and
strong pseudoprimes to small bases):

* One gcd against the primorial of the primes below 100 strips every
  small factor in a single C-level call; only when that gcd is above 1
  do we walk the small primes to read off exponents.  A number coprime
  to all of them skips 25 Python-level modulo operations.
* Primality is the deterministic Miller-Rabin base set that decides
  every integer below 2^64, so pseudoprimes to small prime bases and
  Carmichael numbers are still judged composite.
* Composite leftovers are split with Pollard's rho in Brent's form,
  batching 256 differences into one gcd, retrying with the next
  polynomial constant whenever a cycle closes without a factor.
* Perfect squares are recognised with the exact integer square root
  (never a float), so a square of a prime is factored through its
  root instead of through rho.
* sigma is assembled multiplicatively from the factorisation as
  prod((p**(e+1) - 1) // (p - 1)) in exact big integers, and repeated
  inputs are answered from a cache.

Reads /input/<id>.in and writes /output/<id>.out; falls back to
stdin/stdout when /input holds no file (local testing).
"""
import os
from math import gcd, isqrt

# Primes below 100 and their product (the primorial used for the
# single-gcd small-factor screen).
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
         59, 61, 67, 71, 73, 79, 83, 89, 97)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p

# Deterministic Miller-Rabin bases for n < 2^64 (Sinclair's set).
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Exact primality for n < 2^64 (n odd, coprime to SMALL primes)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def brent_split(n):
    """One nontrivial factor of composite n via Pollard-Brent."""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = r - k
                if step > 256:
                    step = 256
                for _ in range(step):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += step
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # cycle closed dry: next polynomial constant


def collect(n, fac):
    """Add the prime factorisation of n (coprime to SMALL) into fac."""
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
            continue
        root = isqrt(m)
        if root * root == m:
            # Factor the root once, then double its exponents.
            sub = {}
            collect(root, sub)
            for p, e in sub.items():
                fac[p] = fac.get(p, 0) + 2 * e
            continue
        d = brent_split(m)
        stack.append(d)
        stack.append(m // d)


def sigma(x, cache):
    hit = cache.get(x)
    if hit is not None:
        return hit
    n = x
    fac = {}
    if gcd(n, PRIMORIAL) > 1:
        for p in SMALL:
            if p * p > n:
                break
            if n % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                fac[p] = e
                if n == 1:
                    break
    if n > 1:
        # A prime input (the common hard case: no small factor at all)
        # needs no factorisation machinery, just n + 1.
        if not fac and is_prime(n):
            cache[x] = n + 1
            return n + 1
        collect(n, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    cache[x] = total
    return total


def solve(data):
    nums = data.split()
    if not nums:
        return b""
    count = int(nums[0])
    cache = {}
    out = [str(sigma(int(tok), cache)) for tok in nums[1:1 + count]]
    return ("\n".join(out) + "\n").encode()


def main():
    names = []
    if os.path.isdir("/input"):
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name[:-3] + ".out"), "wb") as fh:
            fh.write(solve(data))
    else:
        import sys
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
