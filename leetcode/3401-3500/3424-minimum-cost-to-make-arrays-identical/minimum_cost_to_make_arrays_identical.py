#!/usr/bin/env python3
# LeetCode #3424: Minimum Cost to Make Arrays
# Identical -- Python mirror of the star arm: the
# in-place zip sum of absolute differences against
# k plus the zip sum over the two arrays sorted,
# whichever is smaller. Empty arrays answer 0 for
# k >= 0.


def min_cost(arr, brr, k):
    inplace = sum(abs(a - b) for a, b in zip(arr, brr))
    sorted_cost = sum(abs(a - b) for a, b in zip(sorted(arr), sorted(brr)))
    return min(inplace, k + sorted_cost)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        min_cost([-7, 9, 5], [7, -2, -5], 2),
        min_cost([2, 1], [2, 1], 0),
        min_cost([], [], 5),
        min_cost([5], [-5], 3),
        min_cost([1, 100], [100, 1], 10),
        min_cost([1, 100], [100, 1], 1000),
        min_cost([1, 2, 3], [3, 2, 1], 4),
        min_cost([1, 2, 3], [3, 2, 1], 3),
        min_cost([0, 0], [5, -5], 1),
        min_cost([-100000, 100000], [100000, -100000], 20000000000),
        min_cost([3, 1, 2], [2, 3, 1], 0),
        min_cost([10, -10, 10], [-10, 10, -10], 7),
        min_cost([4, 4, 4], [4, 4, 5], 100),
        min_cost([1, 5, 9], [9, 1, 5], 6),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 10000 values in the constraint
    # value range, k = 1000.
    big_arr = [(i * i) % 200001 - 100000 for i in range(10000)]
    big_brr = [(7 * i * i + 13 * i) % 200001 - 100000 for i in range(10000)]
    print(f"big case: {min_cost(big_arr, big_brr, 1000)}")
    # 2000 random cases: n in 1..8, values in
    # -100000..100000, k in 0..1000000 drawn after
    # the two arrays.
    seed = 3424
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        arr = []
        for _v in range(n):
            seed, r = next_random(seed)
            arr.append(r % 200001 - 100000)
        brr = []
        for _v in range(n):
            seed, r = next_random(seed)
            brr.append(r % 200001 - 100000)
        seed, r = next_random(seed)
        k = r % 1000000
        check = fold_check(check, min_cost(arr, brr, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
