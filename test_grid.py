# @Author: Ibrahim Bashir
# @Date: 13 December 2026
# @Version: 1.0.0

# Automatic checks. Run with: python -m unittest -v
import unittest

from grid import LINES, POWER
from powerflow import line_flows
from search import score, try_everything, one_at_a_time


class GridTests(unittest.TestCase):
    def test_power_balances_at_every_point(self):
        # What flows out of a point, minus what flows in, must equal its power.
        leftover = list(POWER)
        for (start, end, _x, _limit), flow in zip(LINES, line_flows(LINES, POWER)):
            leftover[start] -= flow
            leftover[end] += flow
        for value in leftover:
            self.assertAlmostEqual(value, 0)

    def test_known_answers(self):
        self.assertAlmostEqual(score(LINES, POWER, ()), 14.0, delta=0.05)
        self.assertAlmostEqual(score(LINES, POWER, (3,)), 12.3, delta=0.05)
        self.assertAlmostEqual(score(LINES, POWER, (3, 5)), 10.6, delta=0.05)

    def test_cut_off_point_is_rejected(self):
        # Opening both lines into point 4 leaves it with no power.
        self.assertIsNone(score(LINES, POWER, (6, 7)))

    def test_shortcut_never_beats_trying_everything(self):
        self.assertLessEqual(try_everything(LINES, POWER)[0], one_at_a_time(LINES, POWER)[0] + 1e-9)


if __name__ == "__main__":
    unittest.main()