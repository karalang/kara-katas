#!/usr/bin/env python3
# LeetCode #3398 bench -- Python: the star arm (binary
# search the answer; a run of length L costs L // (k + 1)
# flips for k > 1, and k = 1 costs the smaller alternating
# mismatch count) on 200 random binary strings from the
# LCG: 20000..25000 bits, one eighth of them '1' so runs
# are long, with numOps = n // 20. The checksum folds in
# each answer. Generation is inside the timed region.


def flips_needed(s, k, cap):
    if k == 1:
        mismatches = sum(1 for i, ch in enumerate(s) if (ch == "1") != (i % 2 == 1))
        return min(mismatches, len(s) - mismatches)
    total = 0
    run = 0
    prev = -1
    for ch in s:
        bit = 1 if ch == "1" else 0
        if bit == prev:
            run += 1
        else:
            total += run // (k + 1)
            if total > cap:
                return total
            prev = bit
            run = 1
    return total + run // (k + 1)


def min_length(s, num_ops):
    n = len(s)
    if n == 0:
        return 0
    lo, hi = 1, n
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if flips_needed(s, mid, num_ops) <= num_ops:
            hi = mid
        else:
            lo = mid + 1
    return lo


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3398
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        n = 20000 + r % 5001
        chars = []
        for _ in range(n):
            seed, r = next_random(seed)
            chars.append("1" if r % 8 == 0 else "0")
        s = "".join(chars)
        check = (check * 131 + min_length(s, n // 20)) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
