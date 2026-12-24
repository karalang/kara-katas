#!/usr/bin/env python3
# LeetCode #3445: Maximum Difference Between Even
# and Odd Frequency II -- Python mirror of the star
# arm: enumerate the 20 ordered digit pairs (a, b),
# a != b, and scan once per pair with a sliding
# left edge. While the window [left + 1, r] still
# has length at least k and at least two b's, the
# prefix state at `left` is recorded in a
# four-entry table keeping the minimum prefix
# difference (count_a - count_b) per parity pair,
# and `left` advances; recorded states stay
# eligible for every later r. At each r the best
# substring ending at r pairs the current prefix
# with the recorded state of opposite a-parity
# (freq[a] odd) and equal b-parity (freq[b] even
# and at least 2, never the absent-character 0).
# With no valid substring (outside the statement's
# guarantee) the answer is -1000000000.

INF = 1000000000


def max_difference(s, k):
    digits = [ord(c) - 48 for c in s]
    n = len(digits)
    best = -INF
    for a in range(5):
        for b in range(5):
            if a == b:
                continue
            cur_a = cur_b = pre_a = pre_b = 0
            left = -1
            table = [INF] * 4
            for r in range(n):
                d = digits[r]
                if d == a:
                    cur_a += 1
                if d == b:
                    cur_b += 1
                while r - left >= k and cur_b - pre_b >= 2:
                    idx = (pre_a % 2) * 2 + pre_b % 2
                    if pre_a - pre_b < table[idx]:
                        table[idx] = pre_a - pre_b
                    left += 1
                    ld = digits[left]
                    if ld == a:
                        pre_a += 1
                    if ld == b:
                        pre_b += 1
                want = ((cur_a % 2) ^ 1) * 2 + cur_b % 2
                if table[want] < INF:
                    cand = cur_a - cur_b - table[want]
                    if cand > best:
                        best = cand
    return best


def fold_check(check, got):
    # Normalized, as in the Kara harness: answers
    # can be negative.
    return ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = max_difference
    shown = [
        f("12233", 4),
        f("1122211", 3),
        f("110", 3),
        f("12233", 5),
        f("1122211", 7),
        f("1111122", 2),
        f("111112222111111", 4),
        f("01010", 3),
        f("4444400", 3),
        f("0011", 2),
        f("122", 1),
        f("01234", 1),
        f("000", 3),
        f("", 1),
        f("110", 4),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: "111111100223344" repeated 16
    # times, length 240, k = 50.
    big = "111111100223344" * 16
    print(f"big case: length {len(big)}, answer {f(big, 50)}")
    # 2000 random cases: length 3..14 over digits
    # '0'..'4', k in 1..length.
    seed = 3445
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 3 + r % 12
        chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            chars.append(chr(48 + r % 5))
        seed, r = next_random(seed)
        k = 1 + r % n
        check = fold_check(check, f("".join(chars), k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
