#!/usr/bin/env python3
# LeetCode #3634: Minimum Removals to
# Balance Array -- the star arm mirrored
# in Python. An array is balanced when
# its maximum is at most k times its
# minimum; remove as few elements as
# possible, keeping at least one, so the
# rest is balanced.
#
# Sorting turns every balanced kept set
# into a contiguous window, and a second
# pointer that only moves forward finds
# the widest window sorted[i..j] with
# sorted[j - 1] <= k * sorted[i] for
# each i; the answer is n minus the
# widest width. An empty array is
# outside the constraints and answers 0.
# Output is byte-identical to
# min_removal.kara.
#
#


def min_removal(nums, k):
    if len(nums) == 0:
        return 0
    ordered = sorted(nums)
    n = len(ordered)
    best = 0
    j = 0
    for i in range(n):
        if j < i:
            j = i
        while j < n and ordered[j] <= k * ordered[i]:
            j += 1
        if j - i > best:
            best = j - i
    return n - best


# ---- test harness
# ------------------------
# The first three cases are the examples
# in the README: [2, 1, 5] with k = 2
# answering 1, [1, 6, 2, 9] with k = 3
# answering 2, and [4, 6] with k = 2
# answering 0. Then extras: a single
# element; two distinct elements at k =
# 1; exact duplicates at k = 1; a
# doubling ladder at k = 2, at the exact
# boundary k = 8, and just inside it at
# k = 7; the ladder shuffled; the value
# ceiling against 1 at the k ceiling;
# the exact ceiling product 100000 *
# 10000 = 1000000000; two ceiling values
# at k = 1; a tripling ladder at k = 3
# and k = 9; a case where three
# different windows tie for best; two
# separated triples where the upper
# triple wins; k = 1 with all values
# distinct; a majority value at k = 1;
# and the empty array, outside the
# constraints, answering 0. Answers are
# printed space-separated on the first
# line: 1 2 0 0 1 0 2 0 1 2 1 0 0 3 2 2
# 3 2 1 0. Then a big case folding the
# 125 constructed cases with x, y and z
# each in 0..4 (nums [1 + x, 2 + 2 * y,
# 3 + 3 * z, 5 + x + y], k = 1 + z). And
# 1000 random cases from the LCG (seed
# 3634): n uniform in 1..8, then k
# uniform in 1..5, then n values each
# uniform in 1..20. Every checksum folds
# an answer as check = (check * 131 +
# got) % 1000000007.
#


def fold(check, got):
    return (check * 131 + got) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 8
    k = 1 + rng.next() % 5
    nums = []
    for _i in range(n):
        nums.append(1 + rng.next() % 20)
    return (nums, k)


def constructed_case(x, y, z):
    return ([1 + x, 2 + 2 * y, 3 + 3 * z,
             5 + x + y], 1 + z)


def main():
    cases = [
        ([2, 1, 5], 2),
        ([1, 6, 2, 9], 3),
        ([4, 6], 2),
        ([1], 1),
        ([1, 100], 1),
        ([5, 5, 5], 1),
        ([1, 2, 4, 8], 2),
        ([1, 2, 4, 8], 8),
        ([1, 2, 4, 8], 7),
        ([8, 1, 4, 2], 2),
        ([1, 1000000000], 100000),
        ([10000, 1000000000], 100000),
        ([1000000000, 1000000000], 1),
        ([1, 3, 9, 27, 81], 3),
        ([1, 3, 9, 27, 81], 9),
        ([2, 3, 4, 9, 10], 3),
        ([1, 2, 3, 100, 101, 102], 2),
        ([3, 1, 2], 1),
        ([7, 7, 1, 7], 1),
        ([], 5),
    ]
    print(" ".join(
        str(min_removal(*c)) for c in cases))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                big = fold(big, min_removal(
                    *constructed_case(x, y, z)))
    print(f"big case: checksum {big}")
    rng = Lcg(3634)
    check = 0
    for _case in range(1000):
        check = fold(check, min_removal(
            *random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
