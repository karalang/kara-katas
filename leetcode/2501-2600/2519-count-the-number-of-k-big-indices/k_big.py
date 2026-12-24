#!/usr/bin/env python3
# LeetCode #2519: Count the Number of K-Big Indices --
# Python mirror of the star arm: coordinate compression
# plus a Fenwick tree in both directions. Each element is
# replaced by its 1-based rank among the sorted distinct
# values; a pass queries the prefix below the rank, so
# equal values never count as smaller.


def k_big_indices(nums, k):
    distinct = sorted(set(nums))
    rank = {v: i + 1 for i, v in enumerate(distinct)}
    ranks = [rank[x] for x in nums]
    size = len(distinct)

    def smaller_counts(order):
        tree = [0] * (size + 2)
        counts = [0] * len(nums)
        for i in order:
            r = ranks[i]
            total = 0
            j = r - 1
            while j > 0:
                total += tree[j]
                j -= j & -j
            counts[i] = total
            j = r
            while j <= size:
                tree[j] += 1
                j += j & -j
        return counts

    left = smaller_counts(range(len(nums)))
    right = smaller_counts(range(len(nums) - 1, -1, -1))
    return sum(1 for i in range(len(nums)) if left[i] >= k and right[i] >= k)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 8)
    seed, r = next_random(seed)
    k = 1 + r % min(n, 4)
    return seed, nums, k


def main():
    shown = [
        k_big_indices([2, 3, 6, 5, 2, 3], 2),
        k_big_indices([1, 1, 1], 3),
        k_big_indices([1], 1),
        k_big_indices([], 1),
        k_big_indices([1, 2, 1], 1),
        k_big_indices([1, 2, 1], 2),
        k_big_indices([2, 1, 2], 1),
        k_big_indices([1, 1, 2, 1, 1], 2),
        k_big_indices([1, 1, 2, 1, 1], 3),
        k_big_indices([1, 2, 2, 1], 1),
        k_big_indices([2, 2, 2], 1),
        k_big_indices([1, 2, 3, 4, 5], 1),
        k_big_indices([5, 4, 3, 2, 1], 1),
        k_big_indices([1, 3, 2, 4, 1, 2, 1], 1),
        k_big_indices([1, 3, 2, 4, 1, 2, 1], 2),
        k_big_indices([3, 1, 4, 1, 5, 2, 6, 2], 2),
        k_big_indices([1, 2, 3, 2, 1], 1),
        k_big_indices([2, 3, 6, 5, 2, 3], 1),
        k_big_indices([2, 3, 6, 5, 2, 3], 3),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 0..7 over {1, 2, 3}
    # (base-3 codes), each at k = 1, 2 and 3 -- 9840 cases
    check = 0
    total = 0
    for n in range(0, 8):
        for code in range(3 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append(1 + rest % 3)
                rest //= 3
            for k in range(1, 4):
                got = k_big_indices(nums, k)
                total += got
                check = (check * 131 + got) % 1000000007
    print(f"big sweep: 9840 cases, {total} k-big indices in all, checksum {check}")
    seed = 2519
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums, k = random_case(seed)
        got = k_big_indices(nums, k)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} k-big indices in all, checksum {check}")


if __name__ == "__main__":
    main()
