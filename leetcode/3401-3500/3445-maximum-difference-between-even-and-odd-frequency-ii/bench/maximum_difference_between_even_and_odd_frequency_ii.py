#!/usr/bin/env python3
# LeetCode #3445 bench -- Python: the star arm
# (20 ordered digit pairs, one sliding-left-edge
# scan per pair with a four-entry parity table of
# minimum prefix differences) on 12 random cases
# from the LCG: length 18000..22000 over digits
# '0'..'4', k in 100..5099. The checksum folds in
# each case's answer. Generation is inside the
# timed region.

INF = 1000000000


def max_difference(digits, k):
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3445
    check = 0
    for _case in range(12):
        seed, r = next_random(seed)
        n = 18000 + r % 4001
        seed, r = next_random(seed)
        k = 100 + r % 5000
        digits = []
        for _i in range(n):
            seed, r = next_random(seed)
            digits.append(r % 5)
        got = max_difference(digits, k)
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007
    print(f"12 queries: checksum {check}")


if __name__ == "__main__":
    main()
