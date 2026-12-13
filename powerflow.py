# @Author: Ibrahim Bashir
# @Date: 13 December 2026
# @Version: 1.0.0
# This script works out how much power each line carries (the "direct current" shortcut).


def solve(matrix, values):
    # Solve a set of simultaneous equations. Returns None if there is no single answer.
    # Glue each equation's right-hand side onto the end of its row.
    rows = [row + [value] for row, value in zip(matrix, values)]
    size = len(rows)
    # Deal with one unknown at a time.
    for col in range(size):
        # Pick the row with the biggest number in this column, which keeps rounding errors small.
        best = max(range(col, size), key=lambda r: abs(rows[r][col]))
        # If even the biggest is zero, part of the grid is cut off and there is no answer.
        if abs(rows[best][col]) < 1e-9:
            return None
        rows[col], rows[best] = rows[best], rows[col]
        # Remove this unknown from every other equation.
        for r in range(size):
            if r != col:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    # Each row now holds one unknown, so divide to get its value.
    return [rows[i][size] / rows[i][i] for i in range(size)]


def line_flows(lines, power):
    # Return the power on each line, or None if some point is cut off.
    points = len(power)
    # Start with an empty table, one row and one column per point.
    table = [[0.0] * points for _ in range(points)]
    # Each line connects two points, so it adds to four cells of the table.
    for start, end, reactance, _limit in lines:
        strength = 1 / reactance
        table[start][start] += strength
        table[end][end] += strength
        table[start][end] -= strength
        table[end][start] -= strength
    # Point 0 is the reference (its "angle" is zero), so drop its row and column.
    smaller = [row[1:] for row in table[1:]]
    angles = solve(smaller, power[1:])
    if angles is None:
        return None
    angles = [0.0] + angles
    # Flow on a line = difference in angle between its ends, divided by reactance.
    return [(angles[s] - angles[e]) / x for s, e, x, _limit in lines]


def total_overload(lines, flows):
    # Add up how far every line is above its limit.
    # abs() is used because a flow can be negative, which only means "the other direction".
    return sum(max(0.0, abs(flow) - line[3]) for line, flow in zip(lines, flows))