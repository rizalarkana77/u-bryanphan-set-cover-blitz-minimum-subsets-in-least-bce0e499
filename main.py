#!/usr/bin/env python3
"""Exact minimum set cover solver.

Input:  T, then per case 'U M' and M lines 'k e1 ... ek'.
Output: minimum number of subsets covering {0..U-1}, or -1, one per line.

Branch and bound over Python-int bitmasks: dominated sets are dropped,
a greedy cover gives the first upper bound, and the search branches on
the uncovered element covered by the fewest remaining sets, pruned by a
ceil(uncovered / largest set) bound and a memo of visited remainders.
Standard library only, no network.
"""
import sys

sys.setrecursionlimit(10000)


def solve_one(universe, masks):
    full = (1 << universe) - 1
    if full == 0:
        return 0
    # Drop empty and duplicate sets; keep only maximal (undominated) ones.
    masks = sorted({m & full for m in masks if m & full},
                   key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        if not any(m | k == k for k in kept):
            kept.append(m)
    masks = kept
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1

    # Greedy upper bound.
    uncovered = full
    greedy = 0
    while uncovered:
        best = max(masks, key=lambda m: (m & uncovered).bit_count())
        uncovered &= ~best
        greedy += 1
    best_answer = [greedy]
    if greedy == 1:
        return 1

    # Sets covering each element, largest first.
    covering = [[m for m in masks if m >> e & 1] for e in range(universe)]
    max_size = max(m.bit_count() for m in masks)  # for the ceil lower bound
    seen = {}

    def search(uncovered, depth):
        if not uncovered:
            if depth < best_answer[0]:
                best_answer[0] = depth
            return
        # Lower bound: even the largest set covers max_size new elements.
        need = -(-uncovered.bit_count() // max_size)
        if depth + need >= best_answer[0]:
            return
        if seen.get(uncovered, 1 << 30) <= depth:
            return
        seen[uncovered] = depth
        # Branch on the uncovered element with fewest covering sets.
        branch = None
        rest = uncovered
        while rest:
            low = rest & -rest
            element = low.bit_length() - 1
            options = covering[element]
            if branch is None or len(options) < len(branch):
                branch = options
                if len(options) <= 2:
                    break
            rest ^= low
        for m in branch:
            search(uncovered & ~m, depth + 1)

    search(full, 0)
    return best_answer[0]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    pos = 0
    cases = data[pos]
    pos += 1
    out = []
    for _ in range(cases):
        if pos >= len(data):
            break
        universe, count = data[pos], data[pos + 1]
        pos += 2
        masks = []
        for _ in range(count):
            size = data[pos]
            pos += 1
            mask = 0
            for element in data[pos:pos + size]:
                if 0 <= element < universe:
                    mask |= 1 << element
            pos += size
            masks.append(mask)
        out.append(str(solve_one(universe, masks)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()


def popcount(value):
    """Number of set bits in a non-negative integer mask."""
    return bin(value).count("1")


def mask_covers(mask, universe):
    """True when mask covers every element of the universe mask."""
    return mask & universe == universe
