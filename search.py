# @Author: Ibrahim Bashir
# @Date: 13 December 2026
# @Version: 1.0.0

# Two ways to pick which lines to switch off: try everything, or go one step at a time.
from itertools import combinations

from powerflow import line_flows, total_overload


def score(lines, power, opened):
    # Total overload with the lines in `opened` switched off. None means not allowed.
    # Keep only the lines that are still switched on.
    kept = [line for number, line in enumerate(lines) if number not in opened]
    flows = line_flows(kept, power)
    if flows is None:
        return None
    return total_overload(kept, flows)



def try_everything(lines, power):
    # Test every on/off setting. Returns (best overload, lines opened).
    best = (score(lines, power, ()), ())
    # First try opening 1 line, then every pair, then every three, and so on.
    for how_many in range(1, len(lines) + 1):
        for opened in combinations(range(len(lines)), how_many):
            result = score(lines, power, opened)
            # Only replace the best if clearly better, so ties keep fewer lines opened.
            if result is not None and result < best[0] - 1e-9:
                best = (result, opened)
    return best



def one_at_a_time(lines, power):
    # The shortcut: keep opening the single most helpful line until nothing helps.
    best = (score(lines, power, ()), ())
    while True:
        start = best
        # Try adding each remaining line to the ones already opened.
        for number in range(len(lines)):
            if number in start[1]:
                continue
            opened = tuple(sorted(start[1] + (number,)))
            result = score(lines, power, opened)
            if result is not None and result < best[0] - 1e-9:
                best = (result, opened)
        # Nothing improved in this round, so stop.
        if best == start:
            return best