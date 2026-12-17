# cofinite-divisor-basis

Find the divisibility-minimal integers in a domain that omits a finite set.
This is useful when checking a property that propagates from any divisor to
its multiples. Python 3.10+, standard library only. Copy `divisor_basis.py`
into your project.

The domain consists of integers at least `minimum` (default 2), with any
values in `excluded` removed. All allowed prime numbers are minimal. The
remaining minimal values are composite and can be listed exactly:

```pycon
>>> from divisor_basis import composite_basis, primitive_divisor
>>> composite_basis(4)
(4, 6, 9)
>>> composite_basis(3, excluded=[5])
(4, 10, 25)
>>> primitive_divisor(50, 3, excluded=[5])
10

```

There is no search cutoff: if a minimal composite is written as a product of
two factors greater than one, both factors must be rejected. Enumerate
products from the finite rejected set, discard rejected products, and retain
those with no allowed proper divisor above one. Conversely each retained
product satisfies minimality by this divisor check. For an allowed input,
its smallest allowed divisor must itself be minimal, so the representation
covers the entire infinite domain.

For a rejected set of size r and maximum B, generation stores at most
r(r+1)/2 candidate products and tries at most B divisors per candidate.
Use this for modest finite exclusions. The single-input query instead uses
trial division up to the square root of the input. Supplied numbers must be
plain integers at least 2, not booleans. The query rejects disallowed inputs.

Run `python -B -m doctest README.md` and `python -B -m unittest -v`. Tests
include 200 deterministic comparisons with a separate exhaustive definition.

MIT license.
