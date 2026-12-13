# @Author: Ibrahim Bashir
# @Date: 13 December 2026
# @Version: 1.0.0

# Optional: two phase-shifting transformers (PSTs) instead of on/off switches.
import random

from experiment import random_power
from grid import LINES, POWER
from powerflow import line_flows, total_overload

# Which lines carry a PST (line numbers in LINES, counting from 0).
PST_LINES = (5, 2)
# Each PST has 33 positions, from -16 to +16. The step size is made up for this toy.
POSITIONS = range(-16, 17)
STEP = 1.0


def score(positions, demand=POWER):
    # Total overload with the two PSTs at the given positions.
    power = list(demand)
    extra = [0.0] * len(LINES)
    # A PST pushes extra power along its line, which the rest of the grid must balance.
    for number, position in zip(PST_LINES, positions):
        start, end, reactance, _limit = LINES[number]
        push = position * STEP / reactance
        extra[number] = push
        power[start] -= push
        power[end] += push
    flows = [f + e for f, e in zip(line_flows(LINES, power), extra)]
    return total_overload(LINES, flows)


def try_everything(demand=POWER):
    # Test all 33 x 33 settings.
    return min((score((a, b), demand), (a, b)) for a in POSITIONS for b in POSITIONS)


def one_at_a_time(demand=POWER):
    # Best position for the first PST, then the second, repeated until nothing improves.
    positions = [0, 0]
    best = score(positions, demand)
    improved = True
    while improved:
        improved = False
        for which in (0, 1):
            for candidate in POSITIONS:
                trial = list(positions)
                trial[which] = candidate
                result = score(trial, demand)
                if result < best - 1e-9:
                    best, positions, improved = result, trial, True
    return best, tuple(positions)


def experiment(cases=100, seed=1):
    # Count how often one-at-a-time misses the best answer over many demand levels.
    rng = random.Random(seed)
    gaps = []
    for _ in range(cases):
        demand = random_power(rng)
        gap = one_at_a_time(demand)[0] - try_everything(demand)[0]
        # Tiny differences are rounding noise, not real misses.
        if gap > 1e-6:
            gaps.append(gap)
    print(f"Random cases: {cases}, shortcut missed the best in {len(gaps)}")
    if gaps:
        print(f"Average miss: {sum(gaps) / len(gaps):.2f}   Worst miss: {max(gaps):.2f}")


if __name__ == "__main__":
    print(f"PSTs at zero:       overload {score((0, 0)):.2f}")
    value, positions = try_everything()
    print(f"Try everything:     overload {value:.2f} at {positions}")
    value, positions = one_at_a_time()
    print(f"One PST at a time:  overload {value:.2f} at {positions}")
    experiment()