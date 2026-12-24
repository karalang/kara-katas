#!/usr/bin/env python3
# LeetCode #3394: Check if Grid can be Cut into Sections --
# Python mirror of the star arm: sort the intervals each
# rectangle projects onto one axis and sweep them, tracking
# the furthest end seen so far; a cut can sit where the next
# interval starts at or after that furthest end, and two
# such gaps on either axis give the two cuts.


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


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# One random case: an n x n grid, n in 6..9, with 30 attempts
# to place a rectangle 1..3 wide and 1..3 tall at a random
# position, kept only when it overlaps no rectangle already
# placed (touching edges is allowed). If fewer than three
# landed, unit squares are added in scan order until there
# are three.
def random_case(seed):
    seed, r = next_random(seed)
    n = 6 + r % 4
    rectangles = []
    for _ in range(30):
        seed, r = next_random(seed)
        w = 1 + r % 3
        seed, r = next_random(seed)
        h = 1 + r % 3
        seed, r = next_random(seed)
        x = r % (n - w + 1)
        seed, r = next_random(seed)
        y = r % (n - h + 1)
        rect = [x, y, x + w, y + h]
        if all(rect[2] <= q[0] or q[2] <= rect[0]
               or rect[3] <= q[1] or q[3] <= rect[1]
               for q in rectangles):
            rectangles.append(rect)
    y = 0
    while len(rectangles) < 3 and y < n:
        x = 0
        while len(rectangles) < 3 and x < n:
            rect = [x, y, x + 1, y + 1]
            if all(rect[2] <= q[0] or q[2] <= rect[0]
                   or rect[3] <= q[1] or q[3] <= rect[1]
                   for q in rectangles):
                rectangles.append(rect)
            x += 1
        y += 1
    return seed, n, rectangles


def main():
    shown = [
        check_valid_cuts(5, [[1, 0, 5, 2], [0, 2, 2, 4], [3, 2, 5, 3], [0, 4, 4, 5]]),
        check_valid_cuts(4, [[0, 0, 1, 1], [2, 0, 3, 4], [0, 2, 2, 3], [3, 0, 4, 3]]),
        check_valid_cuts(4, [[0, 2, 2, 4], [1, 0, 3, 2], [2, 2, 3, 4], [3, 0, 4, 2], [3, 2, 4, 4]]),
        check_valid_cuts(3, [[0, 0, 1, 3], [1, 0, 2, 3], [2, 0, 3, 3]]),
        check_valid_cuts(3, [[0, 0, 3, 1], [0, 1, 3, 2], [0, 2, 3, 3]]),
        check_valid_cuts(5, [[0, 0, 2, 2], [1, 3, 3, 5], [3, 0, 5, 2]]),
        check_valid_cuts(4, [[0, 0, 2, 3], [2, 0, 4, 2], [1, 3, 4, 4]]),
        check_valid_cuts(5, [[0, 0, 1, 1], [2, 0, 3, 1], [4, 0, 5, 1]]),
        check_valid_cuts(3, [[0, 0, 3, 1], [0, 1, 1, 3], [2, 1, 3, 3]]),
        check_valid_cuts(3, [[0, 0, 1, 3], [2, 0, 3, 3]]),
        check_valid_cuts(3, [[0, 0, 3, 3]]),
        check_valid_cuts(3, []),
    ]
    print(" ".join(str(x).lower() for x in shown))
    # the big line: 10000 vertical strips side by side on a
    # 10000 x 10000 grid, cut between the first three.
    strips = [[i, 0, i + 1, 10000] for i in range(10000)]
    print(f"big case: {str(check_valid_cuts(10000, strips)).lower()}")
    # 2000 random cases from the placement generator above.
    seed = 3394
    check = 0
    for _ in range(2000):
        seed, n, rectangles = random_case(seed)
        check = fold_check(check, check_valid_cuts(n, rectangles))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
