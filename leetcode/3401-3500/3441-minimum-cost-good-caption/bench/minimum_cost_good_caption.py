#!/usr/bin/env python3
# LeetCode #3441 bench -- Python: the star arm (suffix
# DP over position, last letter and run capped at 3,
# then greedy reconstruction) on 60 random captions
# from the LCG, each 3000..5000 letters over the full
# alphabet. The checksum folds in each answer
# character by character. Generation is inside the
# timed region.


def minimum_cost_good_caption(caption):
    n = len(caption)
    if n < 3:
        return ""
    a = [ord(ch) - 97 for ch in caption]
    inf = 1000000000
    dp = [[[inf] * 26 for _ in range(3)] for _ in range(n + 1)]
    dp[n][2] = [0] * 26
    for pos in range(n - 1, -1, -1):
        av = a[pos]
        nxt = dp[pos + 1]
        vals = [abs(c - av) + nxt[0][c] for c in range(26)]
        order = sorted(range(26), key=lambda c: vals[c])
        best1, best2, argbest = vals[order[0]], vals[order[1]], order[0]
        dp[pos][0] = [abs(c - av) + nxt[1][c] for c in range(26)]
        dp[pos][1] = [abs(c - av) + nxt[2][c] for c in range(26)]
        dp[pos][2] = [
            min(abs(c - av) + nxt[2][c], best2 if c == argbest else best1)
            for c in range(26)
        ]
    budget = min(abs(c - a[0]) + dp[1][0][c] for c in range(26))
    out = []
    prev = 26
    run = 0
    for pos in range(n):
        for c in range(26):
            if prev != 26 and c != prev and run < 3:
                continue
            if c == prev:
                next_cost = dp[pos + 1][1 if run == 1 else 2][c]
            else:
                next_cost = dp[pos + 1][0][c]
            if abs(c - a[pos]) + next_cost == budget:
                out.append(chr(97 + c))
                budget = next_cost
                run = min(3, run + 1) if c == prev else 1
                prev = c
                break
    return "".join(out)


def fold_answer(check, ans):
    if not ans:
        return check * 131 % 1000000007
    for ch in ans:
        check = (check * 131 + ord(ch) - 96) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3441
    check = 0
    for _case in range(60):
        seed, r = next_random(seed)
        n = 3000 + r % 2001
        chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            chars.append(chr(97 + r % 26))
        check = fold_answer(check, minimum_cost_good_caption("".join(chars)))
    print(f"60 queries: checksum {check}")


if __name__ == "__main__":
    main()
