#!/usr/bin/env python3
# LeetCode #3434: Maximum Frequency After Subarray
# Operation -- Python mirror of the star arm: one
# sweep with a 51-entry cnt table, cnt[v] =
# max(cnt[v], cnt[k]) + 1 at each v != k, the gain
# cnt[v] - cnt[k] recorded into best_gain at that
# moment, and the answer cnt[k] + best_gain.


def max_frequency(nums, k):
    cnt = [0] * 51
    best_gain = 0
    for v in nums:
        if v == k:
            cnt[k] += 1
        else:
            cnt[v] = max(cnt[v], cnt[k]) + 1
            best_gain = max(best_gain, cnt[v] - cnt[k])
    return cnt[k] + best_gain


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        max_frequency([1, 2, 3, 4, 5, 6], 1),
        max_frequency([10, 2, 3, 4, 5, 5, 4, 3, 2, 2], 10),
        max_frequency([], 1),
        max_frequency([1], 1),
        max_frequency([2], 1),
        max_frequency([1, 1, 1], 1),
        max_frequency([2, 2, 2], 1),
        max_frequency([2, 1, 2], 1),
        max_frequency([2, 1, 1, 2], 1),
        max_frequency([2, 2, 1, 2, 2], 1),
        max_frequency([1, 2, 1, 2, 1], 1),
        max_frequency([50, 50, 1, 50], 50),
        max_frequency([1, 50, 50, 50], 1),
        max_frequency([3, 3, 3, 1, 1], 3),
        max_frequency([5, 4, 3, 2, 1], 3),
        max_frequency([2, 3, 2, 3, 2], 1),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: [2, 2, 10, 3] repeated 30 times,
    # k = 10, converting 2s gains 60 - 29 = 31 over
    # the 30 existing copies of k, for 61.
    big = []
    for i in range(120):
        if i % 4 == 2:
            big.append(10)
        elif i % 4 == 3:
            big.append(3)
        else:
            big.append(2)
    print(f"big case: {max_frequency(big, 10)}")
    # 2000 random cases: n in 1..10, k in 1..5 and
    # values in 1..5, drawn n, then k, then values.
    seed = 3434
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 10
        seed, r = next_random(seed)
        k = 1 + r % 5
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 5)
        check = fold_check(check, max_frequency(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
