#!/usr/bin/env python3
# LeetCode #3638: Maximum Balanced
# Shipments -- the star arm mirrored in
# Python. A shipment is a contiguous
# subarray, balanced when its last parcel
# weighs strictly less than the maximum
# weight in the shipment; select non-
# overlapping balanced shipments and
# return the maximum possible number.
#
# Cut as early as possible: keep the
# maximum of the current open segment, and
# the first parcel lighter than it closes
# a balanced shipment there, after which a
# fresh segment starts at the next parcel.
# Closing earlier can never hurt, so the
# greedy count is optimal, in O(n) time
# and O(1) extra space. The empty and
# singleton arrays answer 0. Output is
# byte-identical to
# max_balanced_shipments.kara.
#

def max_balanced_shipments(weight):
    ans = 0
    mx = None
    for x in weight:
        if mx is not None and x < mx:
            ans += 1
            mx = None
        elif mx is None:
            mx = x
        else:
            mx = max(mx, x)
    return ans


# ---- test harness
# ------------------------
# The first two cases are the examples in
# the README: [2, 5, 1, 4, 3] answering 2
# and [4, 4] answering 0. Then extras: the
# shortest balanced pair; an increasing
# pair and an equal pair; a falling
# triple, where only one shipment fits
# despite two descents sharing the middle
# parcel; a falling quad answering 2; a
# rising quad; two shipments with a spare
# parcel; one shipment using a peak in the
# middle; a peak then a fall long enough
# for a second shipment; a heavy first
# parcel then only rises; the constraint
# extremes 1 and 1000000000 alternating;
# all equal; descents separated by rises;
# a flat step inside the second shipment;
# a heavy parcel, a light pair and a
# second peak; rises with a flat step and
# no descent; and the empty and singleton
# arrays, outside the constraints,
# answering 0. Answers are printed space-
# separated on the first line: 2 0 1 0 0 1
# 2 0 2 1 2 1 2 0 2 2 2 2 0 0 0. Then a
# big case folding the 125 constructed
# cases with x, y and z each in 0..4
# (weight = [1 + x, 1 + y, 1 + z, 1 + x, 1
# + y]; 5 answer 0, 70 answer 1 and 50
# answer 2). And 1000 random cases from
# the LCG (seed 3638): each case first
# draws a kind; kind 0 draws a length
# uniform in 2..9 and values uniform in
# 1..5, while kind 1 draws a length
# uniform in 2..9, a start uniform in 1..3
# and steps uniform in 0..2, so it is
# nondecreasing and answers 0. Across the
# 1000, answers 0, 1, 2, 3 and 4 occur
# 544, 204, 168, 75 and 9 times. Every
# checksum folds an answer as check =
# (check * 131 + answer) % 1000000007.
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
    kind = rng.next() % 2
    n = 2 + rng.next() % 8
    if kind == 0:
        weight = []
        for _i in range(n):
            weight.append(1 + rng.next() % 5)
        return weight
    cur = 1 + rng.next() % 3
    weight = [cur]
    for _i in range(1, n):
        cur += rng.next() % 3
        weight.append(cur)
    return weight


def constructed_case(x, y, z):
    return [1 + x, 1 + y, 1 + z, 1 + x, 1 + y]


def main():
    cases = [
        [2, 5, 1, 4, 3],
        [4, 4],
        [2, 1],
        [1, 2],
        [1, 1],
        [3, 2, 1],
        [4, 3, 2, 1],
        [1, 2, 3, 4],
        [5, 1, 4, 2, 3],
        [2, 5, 1],
        [1, 5, 4, 3, 2],
        [10, 1, 2, 3, 4, 5],
        [1, 1000000000, 1, 1000000000, 1],
        [7, 7, 7, 7],
        [3, 1, 2, 1],
        [2, 3, 1, 2, 1],
        [1, 3, 2, 2, 1],
        [6, 2, 1, 8, 3],
        [1, 2, 2, 9],
        [],
        [7],
    ]
    shown = []
    for c in cases:
        shown.append(
            str(max_balanced_shipments(c)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                weight = constructed_case(x, y, z)
                big = fold(
                    big,
                    max_balanced_shipments(weight))
    print(f"big case: checksum {big}")
    rng = Lcg(3638)
    check = 0
    for _case in range(1000):
        weight = random_case(rng)
        check = fold(
            check,
            max_balanced_shipments(weight))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
