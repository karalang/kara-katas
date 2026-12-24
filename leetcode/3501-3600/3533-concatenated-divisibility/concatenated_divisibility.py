#!/usr/bin/env python3
# LeetCode #3533: Concatenated
# Divisibility -- Python mirror of the
# star arm: subset remainder sets as
# bitsets, then greedy lexicographic
# construction. For each subset mask,
# dp[mask] is the set of remainders
# modulo k that the decimal
# concatenation of exactly mask's
# elements can take, stored as an int
# bitset (bit r set iff remainder r is
# achievable). Prepending an element i
# to an arrangement of the rest shifts
# every remainder by the same amount --
# the new value is vals[i] *
# 10^(digits of the rest) plus the
# rest's value -- so each transition is
# a rotation of the rest's bitset
# within k bits, OR-ed over the choice
# of first element. The answer exists
# iff bit 0 of dp[full] is set.
# Construction is greedy: at each place
# try the remaining values in ascending
# order (each distinct value once) and
# keep the first whose remainder leaves
# a completable suffix, which the same
# table decides. The out-of-constraint
# empty list answers [].


def digit_count(v):
    d = 1
    while v >= 10:
        v //= 10
        d += 1
    return d


def concatenated_divisibility(nums, k):
    n = len(nums)
    if n == 0:
        return []
    vals = sorted(nums)
    dig = [digit_count(v) for v in vals]
    masks = 1 << n
    total_dig = [0] * masks
    for mask in range(1, masks):
        i = (mask & -mask).bit_length() - 1
        total_dig[mask] = (total_dig[mask - (1 << i)]
                           + dig[i])
    pow10 = [1 % k]
    for _ in range(total_dig[masks - 1]):
        pow10.append(pow10[-1] * 10 % k)
    kmask = (1 << k) - 1
    dp = [0] * masks
    dp[0] = 1
    for mask in range(1, masks):
        bits = 0
        for i in range(n):
            if mask >> i & 1:
                sub = mask - (1 << i)
                s = (vals[i] % k) * pow10[total_dig[sub]] % k
                b = dp[sub]
                bits |= ((b << s) | (b >> (k - s))) & kmask
        dp[mask] = bits
    mask = masks - 1
    if not dp[mask] & 1:
        return []
    out = []
    r = 0
    while mask:
        prev = -1
        for i in range(n):
            if mask >> i & 1 and vals[i] != prev:
                prev = vals[i]
                nr = (r * pow10[dig[i]] + vals[i]) % k
                sub = mask - (1 << i)
                need = (-nr * pow10[total_dig[sub]]) % k
                if dp[sub] >> need & 1:
                    out.append(vals[i])
                    mask = sub
                    r = nr
                    break
    return out


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# One random case: n in 1..=7 drawn
# first; each element's magnitude class
# drawn next (1..=9, 1..=99, or
# 1..=100000, so duplicates and mixed
# digit lengths are common); then k in
# 2..=100.
def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 7
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        cls = r % 3
        seed, r = next_random(seed)
        if cls == 0:
            nums.append(1 + r % 9)
        elif cls == 1:
            nums.append(1 + r % 99)
        else:
            nums.append(1 + r % 100000)
    seed, r = next_random(seed)
    k = 2 + r % 99
    return seed, nums, k


# Fold an answer into the checksum: its
# length first (so [] and [x] differ),
# then each element.
def fold_answer(check, answer):
    c = (check * 131 + len(answer) + 1) % 1000000007
    for v in answer:
        c = (c * 131 + v) % 1000000007
    return c


def show_answer(answer):
    return "[" + ",".join(str(v) for v in answer) + "]"


def main():
    ks = [5, 10, 5, 5, 5, 1, 5, 8, 11, 10,
          10, 11, 1, 9, 11, 5, 7, 3]
    cases = [
        [3, 12, 45],
        [10, 5],
        [1, 2, 3],
        [5],
        [4],
        [1],
        [12, 3, 45],
        [2, 3],
        [2, 2],
        [5, 5, 10],
        [100000],
        [20, 2],
        [3, 1, 2],
        [99, 99, 99],
        [100, 10, 1],
        [],
        [7, 7, 7, 7],
        [10, 10, 5],
    ]
    shown = []
    for i in range(len(cases)):
        shown.append(show_answer(
            concatenated_divisibility(cases[i], ks[i])))
    print(" ".join(shown))
    # The big case: 16 cases of n = 8 with
    # values in 1..=100000 and k in
    # 90..=100, drawn from the LCG (seed
    # 1234567: the 8 values, then k), every
    # answer folded into the checksum.
    seed = 1234567
    check = 0
    for _case in range(16):
        nums = []
        for _i in range(8):
            seed, r = next_random(seed)
            nums.append(1 + r % 100000)
        seed, r = next_random(seed)
        k = 90 + r % 11
        check = fold_answer(
            check, concatenated_divisibility(nums, k))
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed
    # 3533), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3533
    check = 0
    for _case in range(1000):
        seed, nums, k = random_case(seed)
        check = fold_answer(
            check, concatenated_divisibility(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
