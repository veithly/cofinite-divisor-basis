"""Finite representation of the minimal elements of a cofinite divisibility poset."""
from __future__ import annotations
from collections.abc import Iterable
from itertools import combinations_with_replacement
from math import isqrt

def _check(n: int) -> None:
    if type(n) is not int:
        raise TypeError("use an integer (not a bool)")
    if n < 2:
        raise ValueError("expected an integer >= 2")

def _proper(n: int):
    for i in range(2, isqrt(n) + 1):
        q, r = divmod(n, i)
        if not r:
            yield i
            if i != q:
                yield q

def _exclusions(minimum: int, excluded: Iterable[int]) -> frozenset[int]:
    _check(minimum)
    reject = set(range(2, minimum))
    for n in excluded:
        _check(n)
        reject.add(n)
    return frozenset(reject)

def composite_basis(minimum: int = 2, excluded: Iterable[int] = ()) -> tuple[int, ...]:
    """All minimal composites, sorted. All allowed primes belong as well."""
    reject = _exclusions(minimum, excluded)
    products = {a * b for a, b in combinations_with_replacement(reject, 2)}
    return tuple(n for n in sorted(products - reject)
                 if all(d in reject for d in _proper(n)))

def primitive_divisor(n: int, minimum: int = 2, excluded: Iterable[int] = ()) -> int:
    """Return the smallest allowed divisor of n (n itself must be allowed)."""
    _check(n)
    reject = _exclusions(minimum, excluded)
    if n in reject:
        raise ValueError("input is not allowed")
    return min((d for d in _proper(n) if d not in reject), default=n)
