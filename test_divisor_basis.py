from random import Random
from unittest import TestCase, main
from divisor_basis import composite_basis, primitive_divisor

class BasisTests(TestCase):
    def test_default(self):
        self.assertEqual(composite_basis(), ())
        self.assertEqual(primitive_divisor(77), 7)
        self.assertEqual(primitive_divisor(13), 13)

    def test_square_and_product(self):
        self.assertEqual(composite_basis(4), (4, 6, 9))
        self.assertEqual(primitive_divisor(49, 4, [7]), 49)

    def test_holes_do_not_force_all_products(self):
        self.assertEqual(composite_basis(2, [4, 9]), ())
        self.assertEqual(composite_basis(3, (x for x in (2, 5, 2))), (4, 10, 25))
        self.assertEqual(primitive_divisor(60, 3, (x for x in (2, 5))), 3)

    def test_errors(self):
        for err, bad in [(ValueError, 1), (TypeError, False), (TypeError, 3.5)]:
            with self.assertRaises(err):
                composite_basis(bad)
            with self.assertRaises(err):
                primitive_divisor(6, excluded=[bad])
            with self.assertRaises(err):
                primitive_divisor(bad)
        with self.assertRaises(ValueError):
            primitive_divisor(10, 2, [10])

    def test_against_exhaustive_definition(self):
        rng = Random(8301)
        for _ in range(200):
            m = rng.randrange(2, 10)
            holes = set(rng.sample(range(2, 19), rng.randrange(12)))
            candidates = []
            for n in range(m, 19 ** 2 + 1):
                if n in holes:
                    continue
                proper = [d for d in range(2, n) if not n % d]
                allowed = [d for d in proper if d >= m and d not in holes]
                if proper and not allowed:
                    candidates.append(n)
                self.assertEqual(primitive_divisor(n, m, holes), min(allowed, default=n))
            self.assertEqual(composite_basis(m, holes), tuple(candidates))

if __name__ == "__main__":
    main()
