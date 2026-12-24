#!/usr/bin/env python3
# LeetCode #3503: Longest Palindrome After
# Substring Concatenation I -- Python mirror of
# the star arm: palindrome bounds by expanding
# around every centre, plus the match-run DP
# run[i][j] (s backwards from i against t
# forwards from j), combined at every boundary
# of s and of t.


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


def longest_palindrome(s, t):
    sb = s.encode()
    tb = t.encode()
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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, alpha):
    letters = "abcd"
    out = []
    for _i in range(n):
        seed, r = next_random(seed)
        out.append(letters[r % alpha])
    return seed, "".join(out)


def main():
    cases = [
        ("a", "a"),
        ("abc", "def"),
        ("b", "aaaa"),
        ("abcde", "ecdba"),
        ("", ""),
        ("a", ""),
        ("", "z"),
        ("a", "b"),
        ("aa", "bb"),
        ("ab", "ba"),
        ("ab", "a"),
        ("ba", "ab"),
        ("abc", "cba"),
        ("abca", "acba"),
        ("aaaa", "aaaa"),
        ("ab", "cd"),
        ("race", "car"),
        ("ab", "bc"),
    ]
    shown = [longest_palindrome(s, t) for s, t in cases]
    print(" ".join(str(x) for x in shown))
    # the big case: both strings at the
    # constraint maximum length 30, letters in
    # a..d from the LCG (seed 1234567).
    seed, big_s = random_string(1234567, 30, 4)
    seed, big_t = random_string(seed, 30, 4)
    print(f"big case: answer {longest_palindrome(big_s, big_t)}")
    # 1000 random cases from the LCG (seed 3503):
    # each length in 1..=10 drawn before its
    # string, letters in a..c.
    seed = 3503
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 10
        seed, s = random_string(seed, n, 3)
        seed, r = next_random(seed)
        m = 1 + r % 10
        seed, t = random_string(seed, m, 3)
        check = fold_check(check, longest_palindrome(s, t))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
