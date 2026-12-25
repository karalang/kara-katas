#!/usr/bin/env python3
# LeetCode #3572: Maximize Y-Sum by
# Picking a Triplet of Distinct
# X-Values -- Python mirror of the
# star arm: best y per x in a dict,
# then the top three. One pass keeps
# the maximum y for each distinct x;
# the per-x bests are sorted and the
# three largest summed, or -1 when
# fewer than three distinct x values
# exist. Output is byte-identical to
# the Kara arms.


def max_y_sum(x, y):
    best = {}
    for xv, yv in zip(x, y):
        if yv > best.get(xv, 0):
            best[xv] = yv
    vals = sorted(best.values())
    if len(vals) < 3:
        return -1
    return vals[-1] + vals[-2] + vals[-3]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 12
    seed, draw = next_random(seed)
    xmod = 2 + draw % 3
    xs, ys = [], []
    for _ in range(n):
        seed, draw = next_random(seed)
        xs.append(1 + draw % xmod)
        seed, draw = next_random(seed)
        ys.append(1 + draw % 50)
    return seed, xs, ys


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def main():
    xs_cases = [
        [1, 2, 1, 3, 2],
        [1, 2, 1, 2],
        [1, 2, 3],
        [1, 1, 1],
        [1, 2],
        [],
        [7],
        [1, 2, 3, 3],
        [1, 1, 2, 3],
        [3, 2, 1],
        [1, 2, 3, 4],
        [1000000, 999999, 1],
        [1, 2, 1, 2, 3],
        [5, 5, 6, 7, 7],
        [1, 2, 3],
        [2, 2, 2, 1, 3],
    ]
    ys_cases = [
        [5, 3, 4, 6, 2],
        [4, 5, 6, 7],
        [10, 20, 30],
        [5, 6, 7],
        [5, 6],
        [],
        [100],
        [1, 2, 100, 99],
        [100, 99, 1, 1],
        [5, 5, 5],
        [40, 30, 20, 10],
        [1000000, 1000000, 1000000],
        [8, 9, 10, 11, 1],
        [3, 9, 9, 9, 1],
        [1, 1, 1000000],
        [50, 49, 48, 47, 46],
    ]
    shown = [max_y_sum(x, y)
             for x, y in zip(xs_cases, ys_cases)]
    print(" ".join(str(v) for v in shown))
    big = 0
    for d in [1, 2, 3, 4, 5, 10, 20, 40]:
        xs = [1 + i % d for i in range(60)]
        ys = [1 + (i * 37) % 1000
              for i in range(60)]
        big = fold_check(big, max_y_sum(xs, ys))
    for length in [0, 1, 2, 3, 4, 5, 10, 30, 60]:
        xs = [7] * length
        ys = [i + 1 for i in range(length)]
        big = fold_check(big, max_y_sum(xs, ys))
    base_x = [1 + i % 2 for i in range(50)]
    base_y = [1 + (i * 91) % 500
              for i in range(50)]
    big = fold_check(big,
                     max_y_sum(base_x, base_y))
    for p in [0, 1, 25, 49]:
        xs = list(base_x)
        ys = list(base_y)
        xs[p] = 3
        ys[p] = 999
        big = fold_check(big, max_y_sum(xs, ys))
    for t in range(20):
        xs = [1 + i % 5 for i in range(30)]
        ys = [1 + (i * 13 + t * 7) % 97
              for i in range(30)]
        big = fold_check(big, max_y_sum(xs, ys))
    print(f"big case: checksum {big}")
    seed = 3572
    check = 0
    for _case in range(1000):
        seed, xs, ys = random_case(seed)
        check = fold_check(check,
                           max_y_sum(xs, ys))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
