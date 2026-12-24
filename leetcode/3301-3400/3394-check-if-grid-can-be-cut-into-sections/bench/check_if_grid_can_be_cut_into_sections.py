#!/usr/bin/env python3
# LeetCode #3394 bench -- Python: the star arm (sort the
# intervals projected onto each axis, sweep for two gaps)
# on 6000 random domino tilings of a 30 x 30 grid from the
# LCG: cells are scanned in order and each empty cell takes
# a domino in a random direction when it fits, the other
# direction when it does not, or a unit square when neither
# does. Most tilings block every pair of cuts, so both axes
# are sorted and swept in full. The checksum folds in each
# answer.


def can_cut(rectangles, lo, hi):
    intervals = sorted((r[lo], r[hi]) for r in rectangles)
    if not intervals:
        return False
    furthest = intervals[0][1]
    cuts = 0
    for start, end in intervals[1:]:
        if start >= furthest:
            cuts += 1
            if cuts >= 2:
                return True
        furthest = max(furthest, end)
    return False


def check_valid_cuts(n, rectangles):
    return can_cut(rectangles, 0, 2) or can_cut(rectangles, 1, 3)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_tiling(seed):
    g = 30
    occupied = [False] * (g * g)
    rectangles = []
    for y in range(g):
        for x in range(g):
            if occupied[y * g + x]:
                continue
            seed, r = next_random(seed)
            horizontal = r % 2 == 0
            if horizontal and x + 1 < g and not occupied[y * g + x + 1]:
                occupied[y * g + x] = True
                occupied[y * g + x + 1] = True
                rectangles.append([x, y, x + 2, y + 1])
            elif not horizontal and y + 1 < g \
                    and not occupied[(y + 1) * g + x]:
                occupied[y * g + x] = True
                occupied[(y + 1) * g + x] = True
                rectangles.append([x, y, x + 1, y + 2])
            elif x + 1 < g and not occupied[y * g + x + 1]:
                occupied[y * g + x] = True
                occupied[y * g + x + 1] = True
                rectangles.append([x, y, x + 2, y + 1])
            elif y + 1 < g and not occupied[(y + 1) * g + x]:
                occupied[y * g + x] = True
                occupied[(y + 1) * g + x] = True
                rectangles.append([x, y, x + 1, y + 2])
            else:
                occupied[y * g + x] = True
                rectangles.append([x, y, x + 1, y + 1])
    return seed, rectangles


def main():
    seed = 3394
    check = 0
    for _ in range(6000):
        seed, rectangles = random_tiling(seed)
        check = (check * 131
                 + (1 if check_valid_cuts(30, rectangles) else 0)) % 1000000007
    print(f"6000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
