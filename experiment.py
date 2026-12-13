# @Author: Ibrahim Bashir
# @Date: 13 December 2026
# @Version: 1.0.0

# How often does the shortcut miss the best answer? Try many random demand levels.
import random

from grid import LINES
from search import try_everything, one_at_a_time


def random_power(rng):
    # Invent customer demand at points 1 to 4. Point 0 supplies all of it.
    demands = [rng.randint(0, 90) for _ in range(4)]
    return [sum(demands)] + [-d for d in demands]


def main(cases=300, seed=1):
    # A fixed seed makes the "random" numbers the same on every run.
    rng = random.Random(seed)
    gaps = []
    for _ in range(cases):
        power = random_power(rng)
        best = try_everything(LINES, power)[0]
        quick = one_at_a_time(LINES, power)[0]
        # Record the difference only when the shortcut did worse.
        if quick > best + 1e-6:
            gaps.append(quick - best)
    print(f"Cases tried: {cases}")
    print(f"Shortcut missed the best answer: {len(gaps)} times ({100 * len(gaps) / cases:.1f}%)")
    if gaps:
        print(f"Average miss: {sum(gaps) / len(gaps):.2f}   Worst miss: {max(gaps):.2f}")


if __name__ == "__main__":
    main()