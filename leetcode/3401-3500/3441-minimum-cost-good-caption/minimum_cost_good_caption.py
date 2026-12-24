#!/usr/bin/env python3
# LeetCode #3441: Minimum Cost Good Caption -- Python
# mirror of the star arm: a suffix DP over (position,
# last letter, run length capped at 3), then a greedy
# reconstruction. Run 1 or 2 must continue with the
# same letter; run 3 may continue or switch, and the
# switch option needs only the smallest and second
# smallest "start a block with c here" values.
# Reconstruction takes the smallest letter that still
# achieves the optimal remaining cost at each
# position, giving the lexicographically smallest
# minimum-cost caption. Output is byte-identical to
# the Kara arms.


def minimum_cost_good_caption(caption):
    n = len(caption)
    if n < 3:
        return ""
    a = [ord(ch) - 97 for ch in caption]
    inf = 1000000000
    # dp[pos][kind][c], kind 0/1/2 for a current run
    # of c of length 1 / 2 / at least 3.
    dp = [[[inf] * 26 for _ in range(3)] for _ in range(n + 1)]
    dp[n][2] = [0] * 26
    for pos in range(n - 1, -1, -1):
        av = a[pos]
        nxt = dp[pos + 1]
        # Starting a new block with letter c at pos.
        vals = [abs(c - av) + nxt[0][c] for c in range(26)]
        order = sorted(range(26), key=lambda c: vals[c])
        best1, best2, argbest = vals[order[0]], vals[order[1]], order[0]
        dp[pos][0] = [abs(c - av) + nxt[1][c] for c in range(26)]
        dp[pos][1] = [abs(c - av) + nxt[2][c] for c in range(26)]
        dp[pos][2] = [
            min(abs(c - av) + nxt[2][c], best2 if c == argbest else best1)
            for c in range(26)
        ]
    # Greedy reconstruction against the remaining
    # budget, smallest feasible letter first.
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


def show(ans):
    return ans if ans else "[]"


def fold_answer(check, ans):
    if not ans:
        return check * 131 % 1000000007
    for ch in ans:
        check = (check * 131 + ord(ch) - 96) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, m):
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % m))
    return seed, "".join(chars)


def main():
    f = minimum_cost_good_caption
    shown = [
        show(f("cdcd")),
        show(f("aca")),
        show(f("bc")),
        show(f("")),
        show(f("a")),
        show(f("ab")),
        show(f("aaa")),
        show(f("abc")),
        show(f("zyx")),
        show(f("aaabbb")),
        show(f("abca")),
        show(f("aabbaa")),
        show(f("abcd")),
        show(f("dcba")),
        show(f("aaab")),
        show(f("abbb")),
        show(f("aabbcc")),
        show(f("zzz")),
    ]
    print(" | ".join(shown))
    # the big case: "aaabbbcccddd" repeated 25 times,
    # length 300 and already good, so it is its own
    # answer at cost 0. The answer is folded into a
    # checksum rather than printed at length 300.
    big = "aaabbbcccddd" * 25
    print(f"big case: length 300, answer checksum {fold_answer(0, f(big))}")
    # 2000 random cases: 1..12 letters over the first
    # 2..5 letters of the alphabet.
    seed = 3441
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        m = 2 + r % 4
        seed, s = random_string(seed, n, m)
        check = fold_answer(check, f(s))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
