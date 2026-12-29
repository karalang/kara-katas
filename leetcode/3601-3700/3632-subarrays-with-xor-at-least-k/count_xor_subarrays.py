#!/usr/bin/env python3
# LeetCode #3632: Subarrays with XOR
# at Least K -- the star arm mirrored
# in Python. Return the number of
# contiguous subarrays of nums whose
# bitwise XOR is at least k.
#
# A subarray ending at the current
# position XORs to pref ^ q, where
# pref is the running prefix XOR and q
# an earlier prefix (the empty prefix
# 0 included), so each new pref counts
# the earlier prefixes q with pref ^ q
# >= k in a binary trie over bits 30
# down to 0, then joins the trie. The
# query keeps the XOR tied with k bit
# by bit: where k has bit 0, the
# branch whose XOR bit is 1 is already
# greater and its whole count is
# taken, while the XOR-bit-0 branch
# stays tied; where k has bit 1, only
# the XOR-bit-1 branch stays tied.
# Still tied after bit 0 means the XOR
# equals k, and that count is taken
# too. Output is byte-identical to
# count_xor_subarrays.kara.


def trie_insert(child0, child1, cnt, value):
    node = 0
    cnt[node] += 1
    for b in range(30, -1, -1):
        bit = (value >> b) & 1
        if bit == 0:
            if child0[node] == -1:
                child0[node] = len(cnt)
                child0.append(-1)
                child1.append(-1)
                cnt.append(0)
            node = child0[node]
        else:
            if child1[node] == -1:
                child1[node] = len(cnt)
                child0.append(-1)
                child1.append(-1)
                cnt.append(0)
            node = child1[node]
        cnt[node] += 1


def trie_query(child0, child1, cnt, pref, k):
    node = 0
    total = 0
    for b in range(30, -1, -1):
        if node == -1:
            break
        pb = (pref >> b) & 1
        kb = (k >> b) & 1
        if kb == 0:
            greater = (child1[node] if pb == 0
                       else child0[node])
            if greater != -1:
                total += cnt[greater]
            node = (child0[node] if pb == 0
                    else child1[node])
        else:
            node = (child1[node] if pb == 0
                    else child0[node])
    if node != -1:
        total += cnt[node]
    return total


def count_xor_subarrays(nums, k):
    child0 = [-1]
    child1 = [-1]
    cnt = [0]
    trie_insert(child0, child1, cnt, 0)
    pref = 0
    ans = 0
    for v in nums:
        pref = pref ^ v
        ans += trie_query(child0, child1,
                          cnt, pref, k)
        trie_insert(child0, child1, cnt, pref)
    return ans


# ---- test harness
# The first two cases are the examples
# in the README: [3, 1, 2, 3] with k =
# 2 answering 6 and [0, 0, 0] with k =
# 0 answering 6. Then extras: the
# empty array (outside the
# constraints) with k = 0; a lone 0 at
# k = 0 and k = 1; a lone 1 at k = 1
# and k = 2; a lone 5 at k = 5 and k =
# 6; the first example at k = 0 (every
# subarray) and k = 7 (none, since no
# subarray XOR reaches 7); [1, 2, 3]
# at k = 2; [8, 9, 10, 11, 12] at k =
# 3; a lone 10^9 at k = 10^9; two
# copies of 10^9 at k = 1 (the
# singletons count, the pair XORs to
# 0) and at k = 0; [7, 7, 7] at k = 7;
# [2, 3, 1] at k = 3; and [0, 1, 0, 1]
# at k = 1. Answers are printed space-
# separated on the first line: 6 6 0 1
# 0 1 0 1 0 10 0 3 12 1 2 3 4 1 6.
# Then a big case folding the 125
# constructed arrays [a, b, c, a ^ b ^
# c, a + b] with k = (a + 2 * b + 3 *
# c) % 9 for a, b and c each in 0..4.
# And 1000 random cases from the LCG
# (seed 3632): length uniform in 0..8,
# each element drawn from the eight
# slots [0, 1, 2, 3, 7, 8, 536870912,
# 1000000000] (draw % 8), then k drawn
# from the same slots, so small values
# collide often and the high bits are
# exercised too. Answers can exceed
# the checksum modulus at constraint
# scale, so every checksum folds an
# answer as check = (check * 131 + got
# % 1000000007) % 1000000007, reducing
# got first.


def fold(check, got):
    return (check * 131
            + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


SLOTS = [0, 1, 2, 3, 7, 8,
         536870912, 1000000000]


def random_nums(rng):
    n = rng.next() % 9
    return [SLOTS[rng.next() % 8]
            for _i in range(n)]


def main():
    cases = [
        [3, 1, 2, 3], [0, 0, 0], [],
        [0], [0], [1], [1], [5], [5],
        [3, 1, 2, 3], [3, 1, 2, 3],
        [1, 2, 3], [8, 9, 10, 11, 12],
        [1000000000],
        [1000000000, 1000000000],
        [1000000000, 1000000000],
        [7, 7, 7], [2, 3, 1], [0, 1, 0, 1],
    ]
    ks = [
        2, 0, 0, 0, 1, 1, 2, 5, 6,
        0, 7, 2, 3, 1000000000, 1, 0,
        7, 3, 1,
    ]
    print(" ".join(
        str(count_xor_subarrays(nums, k))
        for nums, k in zip(cases, ks)))
    big = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                nums = [a, b, c,
                        a ^ b ^ c, a + b]
                k = (a + 2 * b + 3 * c) % 9
                big = fold(
                    big,
                    count_xor_subarrays(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3632)
    check = 0
    for _case in range(1000):
        nums = random_nums(rng)
        k = SLOTS[rng.next() % 8]
        check = fold(
            check,
            count_xor_subarrays(nums, k))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
