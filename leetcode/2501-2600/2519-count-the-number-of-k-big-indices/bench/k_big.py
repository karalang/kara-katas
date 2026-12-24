#!/usr/bin/env python3
# LeetCode #2519 bench -- Python: the star arm (coordinate
# compression plus a Fenwick tree in both directions) on
# 100 random cases from the LCG: 1..32768 elements each,
# k in 1..100, values 1..32768 (the LCG output range,
# shifted by one).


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


def main():
    seed = 2519
    check = 0
    for _ in range(100):
        seed, r = next_random(seed)
        n = 1 + r % 32768
        seed, r = next_random(seed)
        k = 1 + r % 100
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r)
        got = k_big_indices(nums, k)
        check = (check * 131 + got) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
