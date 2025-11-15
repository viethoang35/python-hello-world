"""fibonacci.py

Several Fibonacci implementations and a small demo.

Functions:
- fib_recursive(n): naive recursion (exponential time)
- fib_memo(n): recursion with memoization (linear time)
- fib_iter(n): iterative, O(n) time, O(1) space
- fib_generator(): infinite Fibonacci generator
- fib_fast_doubling(n): fast doubling algorithm (O(log n))

Usage examples are in the `__main__` block.
"""
from typing import Generator, Tuple


def fib_recursive(n: int) -> int:
    """Naive recursive Fibonacci. Very slow for n > ~30.

    Returns F(n) where F(0)=0, F(1)=1.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memo(n: int, _cache=None) -> int:
    """Recursive Fibonacci with memoization (top-down)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if _cache is None:
        _cache = {}
    if n < 2:
        return n
    if n in _cache:
        return _cache[n]
    _cache[n] = fib_memo(n - 1, _cache) + fib_memo(n - 2, _cache)
    return _cache[n]


def fib_iter(n: int) -> int:
    """Iterative Fibonacci. O(n) time, O(1) space."""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_generator() -> Generator[int, None, None]:
    """Infinite generator yielding Fibonacci numbers starting at F(0)=0."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def fib_fast_doubling(n: int) -> int:
    """Fast doubling algorithm that computes F(n) in O(log n) time.

    Uses the identities:
      F(2k) = F(k) * [2*F(k+1) − F(k)]
      F(2k+1) = F(k+1)^2 + F(k)^2

    Returns F(n).
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    def _fd(k: int) -> Tuple[int, int]:
        # returns (F(k), F(k+1))
        if k == 0:
            return (0, 1)
        f_k, f_k1 = _fd(k // 2)
        c = f_k * (2 * f_k1 - f_k)
        d = f_k * f_k + f_k1 * f_k1
        if k % 2 == 0:
            return (c, d)
        else:
            return (d, c + d)

    return _fd(n)[0]


if __name__ == "__main__":
    # Demo: print first 10 Fibonacci numbers via the different methods
    print("First 10 Fibonacci numbers (iterative):")
    print([fib_iter(i) for i in range(10)])

    print("First 10 Fibonacci numbers (memo):")
    print([fib_memo(i) for i in range(10)])

    print("Generator (first 10):")
    from itertools import islice

    gen = fib_generator()
    print([next(gen) for _ in range(10)])

    print("Fast doubling F(100): length and value sample")
    big = fib_fast_doubling(100)
    print("len(F(100))=", len(str(big)))
    print(big)

    # Show that fast doubling handles large n quickly
    print("Digits in F(10000):", len(str(fib_fast_doubling(10000))))
