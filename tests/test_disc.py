import unittest
import random
from src.models import Point
from src.brute_force import smallest_enclosing_disc_brute_force
from src.optimal import smallest_enclosing_disc_optimal


class TestSmallestEnclosingDisc(unittest.TestCase):
    def test_empty_and_single_point(self):
        self.assertEqual(smallest_enclosing_disc_optimal([]).radius, 0.0)
        single = smallest_enclosing_disc_optimal([Point(5, 7)])
        self.assertEqual(single.center, Point(5, 7))
        self.assertEqual(single.radius, 0.0)

    def test_square_four_points(self):
        pts = [Point(0, 0), Point(2, 0), Point(0, 2), Point(2, 2)]
        bf = smallest_enclosing_disc_brute_force(pts)
        opt = smallest_enclosing_disc_optimal(pts)
        self.assertAlmostEqual(bf.radius, opt.radius, places=6)
        self.assertAlmostEqual(opt.center.x, 1.0, places=6)
        self.assertAlmostEqual(opt.center.y, 1.0, places=6)

    def test_collinear_points(self):
        pts = [Point(0, 0), Point(1, 1), Point(2, 2), Point(4, 4)]
        bf = smallest_enclosing_disc_brute_force(pts)
        opt = smallest_enclosing_disc_optimal(pts)
        self.assertAlmostEqual(bf.radius, opt.radius, places=6)
        self.assertAlmostEqual(opt.center.x, 2.0, places=6)
        self.assertAlmostEqual(opt.center.y, 2.0, places=6)

    def test_random_consistency(self):
        rng = random.Random(123)
        pts = [Point(rng.uniform(-100, 100), rng.uniform(-100, 100)) for _ in range(35)]
        bf = smallest_enclosing_disc_brute_force(pts)
        opt = smallest_enclosing_disc_optimal(pts)
        self.assertAlmostEqual(bf.radius, opt.radius, places=5)
        self.assertAlmostEqual(bf.center.x, opt.center.x, places=5)
        self.assertAlmostEqual(bf.center.y, opt.center.y, places=5)


if __name__ == "__main__":
    unittest.main()