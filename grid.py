# @Author: Ibrahim Bashir
# @Date: 13 December 2026
# @Version: 1.0.0
# This script is for the made-up power grid. All numbers come from a toy example, not a real network.

# Each line is (from point, to point, reactance, limit).
# Reactance is how strongly the line resists flow. Limit is the most it can safely carry.
LINES = [
    (0, 1, 1.0, 60),
    (1, 2, 1.0, 60),
    (0, 2, 0.5, 60),
    (2, 3, 1.0, 60),
    (0, 3, 1.0, 60),
    (1, 3, 0.5, 40),
    (3, 4, 1.0, 60),
    (2, 4, 1.0, 60),
]

# Power at each point: positive means a power station, negative means customers.
# The five numbers add up to zero, because power made must equal power used.
POWER = [150, -20, -30, -20, -80]