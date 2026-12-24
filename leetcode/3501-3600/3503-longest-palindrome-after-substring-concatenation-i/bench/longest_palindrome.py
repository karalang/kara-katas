#!/usr/bin/env python3
# LeetCode #3503 bench -- Python: the star arm
# (palindrome bounds by centre expansion plus
# the match-run DP, combined at every boundary)
# on 10000 random string pairs of length 30
# (the constraint maximum) over a..d from the
# LCG (seed 3503). Generation is inside the
# timed region. The checksum folds in every
# answer.


def pal_bounds(b):
    n = len(b)
    start = [0] * (n + 1)
    end = [0] * (n + 1)
    for center in range(n):
        lo = hi = center
        while lo >= 0 and hi < n and b[lo] == b[hi]:
            length = hi - lo + 1
            start[lo] = max(start[lo], length)
            end[hi + 1] = max(end[hi + 1], length)
            lo -= 1
            hi += 1
        lo, hi = center - 1, center
        while lo >= 0 and hi < n and b[lo] == b[hi]:
            length = hi - lo + 1
            start[lo] = max(start[lo], length)
            end[hi + 1] = max(end[hi + 1], length)
            lo -= 1
            hi += 1
    return start, end


def longest_palindrome(sb, tb):
    n = len(sb)
    m = len(tb)
    s_start, _s_end = pal_bounds(sb)
    _t_start, t_end = pal_bounds(tb)
    run = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if sb[i] == tb[j]:
                v = 1
                if i > 0 and j + 1 < m:
                    v += run[i - 1][j + 1]
                run[i][j] = v
    ans = 0
    for q in range(m + 1):
        best_a = max((run[i][q] for i in range(n)), default=0) if q < m else 0
        ans = max(ans, t_end[q] + 2 * best_a)
    for p in range(n + 1):
        best_b = max(run[p - 1], default=0) if p > 0 else 0
        ans = max(ans, s_start[p] + 2 * best_b)
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3503
    check = 0
    for _case in range(10000):
        sb = []
        for _i in range(30):
            seed, r = next_random(seed)
            sb.append(97 + r % 4)
        tb = []
        for _i in range(30):
            seed, r = next_random(seed)
            tb.append(97 + r % 4)
        check = (check * 131 + longest_palindrome(sb, tb)) % 1000000007
    print(f"10000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
