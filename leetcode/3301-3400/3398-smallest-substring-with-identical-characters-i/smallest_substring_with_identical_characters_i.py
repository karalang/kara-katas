#!/usr/bin/env python3
# LeetCode #3398: Smallest Substring With Identical
# Characters I -- Python mirror of the star arm:
# binary-search the smallest k whose flip count fits in
# num_ops. For k > 1 a run of length L needs L // (k + 1)
# flips, summed over the runs; k = 1 must alternate, so
# it costs the smaller mismatch count against the two
# alternating strings.


def flips_needed(s, k, cap):
    if k == 1:
        mismatches = sum(1 for i, ch in enumerate(s) if int(ch) != i % 2)
        return min(mismatches, len(s) - mismatches)
    total = 0
    run = 0
    prev = -1
    for ch in s:
        bit = int(ch)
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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_bits(seed, n):
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append("1" if r % 4 == 0 else "0")
    return seed, "".join(chars)


def main():
    shown = [
        min_length("000001", 1),
        min_length("0000", 2),
        min_length("0101", 0),
        min_length("", 0),
        min_length("0", 0),
        min_length("0", 1),
        min_length("00", 0),
        min_length("00", 1),
        min_length("000", 0),
        min_length("000", 1),
        min_length("0000", 1),
        min_length("00000", 1),
        min_length("00000", 2),
        min_length("00100", 0),
        min_length("00100", 1),
        min_length("010", 0),
        min_length("0011", 1),
        min_length("000111", 2),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 1000 zeros with 333 flips leaves runs
    # of at most 2, and alternating would take 500.
    print(f"big case: {min_length('0' * 1000, 333)}")
    # 2000 random cases: 1..80 bits, numOps up to a third
    # of the length.
    seed = 3398
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 80
        seed, r = next_random(seed)
        num_ops = r % (n // 3 + 1)
        seed, s = random_bits(seed, n)
        check = fold_check(check, min_length(s, num_ops))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
