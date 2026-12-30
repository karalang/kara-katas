#!/usr/bin/env python3
# Bench for LeetCode #3694: the star arm on
# 200 cases generated in the loop. The LCG
# seeded 3694 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is a
# string of 10000 moves, each letter
# "UDLR"[draw % 4] after one LCG step, followed
# by one more draw giving k uniform in
# 1..10000, so about 5000 windows slide per
# case and the distinct final points run from
# 19 to 2467, about 1279 on average. Each case
# sums the total displacement and the first
# window, then slides the window, inserting
# total minus window into a set of points;
# generation is inside the timed region for
# every implementation. The sink folds each
# result as fold(check, result), where
# fold(check, v) = (check * 131 + v) %
# 1000000007, and prints "200 cases:
# checksum N".


DELTAS = {"U": (0, 1), "D": (0, -1),
          "L": (-1, 0), "R": (1, 0)}


def distinct_points(s, k):
    n = len(s)
    if k < 1 or k > n:
        return 0
    total_x = 0
    total_y = 0
    for c in s:
        dx, dy = DELTAS.get(c, (0, 0))
        total_x += dx
        total_y += dy
    win_x = 0
    win_y = 0
    for c in s[:k]:
        dx, dy = DELTAS.get(c, (0, 0))
        win_x += dx
        win_y += dy
    seen = {(total_x - win_x,
              total_y - win_y)}
    for start in range(1, n - k + 1):
        out = DELTAS.get(s[start - 1], (0, 0))
        inn = DELTAS.get(s[start + k - 1],
                         (0, 0))
        win_x += inn[0] - out[0]
        win_y += inn[1] - out[1]
        seen.add((total_x - win_x,
                  total_y - win_y))
    return len(seen)


def main():
    state = 3694
    check = 0
    for _case in range(200):
        cs = []
        for _i in range(10000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            cs.append(
                "UDLR"[(state // 65536) % 4])
        state = (state * 1103515245
                 + 12345) % 2147483648
        k = 1 + (state // 65536) % 10000
        check = (check * 131
                 + distinct_points(
                     "".join(cs), k)) \
            % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
