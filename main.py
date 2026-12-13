# @Author: Ibrahim Bashir
# @Date: 13 December 2026
# @Version: 1.0.0

# Run this file to see the results for the toy grid.
import sys
from grid import LINES, POWER
from search import score, try_everything, one_at_a_time


def names(opened):
    # Turn line numbers into readable text such as '2-3, 1-3'.
    return ", ".join(f"{LINES[n][0]}-{LINES[n][1]}" for n in opened) or "none"


def main():
    print(f"All lines on:        overload {score(LINES, POWER, ()):.1f}")
    best_value, best_opened = try_everything(LINES, POWER)
    print(f"Try everything:      overload {best_value:.1f}, opened: {names(best_opened)}")
    quick_value, quick_opened = one_at_a_time(LINES, POWER)
    print(f"One step at a time:  overload {quick_value:.1f}, opened: {names(quick_opened)}")
    # Each line is either on or off, so the count doubles with every extra line.
    print(f"Settings to test with {len(LINES)} lines: {2 ** len(LINES)}")
    print(f"Settings to test with 40 lines: {2 ** 40:,}")


if __name__ == "__main__":
    main()
    # A double-clicked .exe closes its window at once, so wait for the reader.
    if getattr(sys, "frozen", False):
        input("Press Enter to close.")