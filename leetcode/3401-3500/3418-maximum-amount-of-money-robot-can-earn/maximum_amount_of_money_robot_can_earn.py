#!/usr/bin/env python3
# LeetCode #3418: Maximum Amount of Money Robot Can
# Earn -- Python mirror of the star arm: rolling-row
# DP with three neutralization layers. prev[j] /
# cur[j] is a 3-list whose k-th entry is the best
# total reaching that cell having neutralized at most
# k robbers so far. Stepping onto a cell of value v
# either pays it -- best predecessor in the same
# layer, plus v -- or, when v is negative and k > 0,
# neutralizes it: best predecessor in layer k - 1,
# plus 0. Two rows of layers are all the state.


def maximum_amount(coins):
    if not coins or not coins[0]:
        return 0
    m = len(coins)
    n = len(coins[0])
    neg = -1000000000
    prev = [[neg, neg, neg] for _ in range(n)]
    for i in range(m):
        cur = [[neg, neg, neg] for _ in range(n)]
        for j in range(n):
            v = coins[i][j]
            for k in range(3):
                if i == 0 and j == 0:
                    best = 0
                    best_prev_layer = 0
                else:
                    best = neg
                    best_prev_layer = neg
                    if i > 0:
                        best = max(best, prev[j][k])
                        if k > 0:
                            best_prev_layer = max(best_prev_layer, prev[j][k - 1])
                    if j > 0:
                        best = max(best, cur[j - 1][k])
                        if k > 0:
                            best_prev_layer = max(
                                best_prev_layer, cur[j - 1][k - 1]
                            )
                cand = best + v
                if v < 0 and k > 0:
                    cand = max(cand, best_prev_layer)
                cur[j][k] = cand
        prev = cur
    return prev[n - 1][2]


def fold_check(check, got):
    # answers can be negative, so fold back into range
    return ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        maximum_amount([[0, 1, -1], [1, -2, 3], [2, -3, 4]]),
        maximum_amount([[10, 10, 10], [10, 10, 10]]),
        maximum_amount([]),
        maximum_amount([[-5]]),
        maximum_amount([[0]]),
        maximum_amount([[-5, -6, -7]]),
        maximum_amount([[-1, -2], [-3, -4]]),
        maximum_amount([[5, -100, 5]]),
        maximum_amount([[-1000, 1000], [1000, -1000]]),
        maximum_amount([[3, -1, 2], [-4, 5, -2], [1, -3, 6]]),
        maximum_amount([[1, 2, 3], [4, 5, 6]]),
        maximum_amount([[-2], [3], [-4], [5]]),
        maximum_amount([[7, -3, -3, -3, 7]]),
        maximum_amount([[-10, -10], [-10, 50]]),
        maximum_amount([[2, -5, 2], [-5, 2, -5], [2, -5, 2]]),
        maximum_amount([[100, -1, -1, -1]]),
        maximum_amount([[-1, -1, -1, 100]]),
        maximum_amount([[4, 4, -9], [4, -9, 4], [-9, 4, 4]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: a 12x12 grid with
    # v = ((31i + 17j) % 9) - 4.
    big = [[(31 * i + 17 * j) % 9 - 4 for j in range(12)] for i in range(12)]
    print(f"big case: {maximum_amount(big)}")
    # 2000 random cases: m, n in 1..6, values in -5..5.
    seed = 3418
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = 1 + r % 6
        seed, r = next_random(seed)
        n = 1 + r % 6
        grid = []
        for _i in range(m):
            row = []
            for _j in range(n):
                seed, r = next_random(seed)
                row.append(r % 11 - 5)
            grid.append(row)
        check = fold_check(check, maximum_amount(grid))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
