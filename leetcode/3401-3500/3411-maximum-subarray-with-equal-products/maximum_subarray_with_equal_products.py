#!/usr/bin/env python3
# LeetCode #3411: Maximum Subarray With Equal
# Products -- Python mirror of the star arm: a sliding
# window over the pairwise-coprime subarrays, tracked
# by prime-factor counts. For length at least three,
# prod == gcd * lcm holds exactly when the elements
# are pairwise coprime; values are at most 10, so the
# only primes are 2, 3, 5 and 7, counts[p] is how many
# window elements p divides (1s divide by none), and
# `bad` counts primes dividing two or more window
# elements. Any pair obeys the identity even when not
# coprime, so the answer is floored at min(n, 2),
# which also fixes the empty and singleton answers.


def max_length(nums):
    n = len(nums)
    counts = [0] * 8
    bad = 0
    left = 0
    ans = 0
    for right in range(n):
        for p in (2, 3, 5, 7):
            if nums[right] % p == 0:
                counts[p] += 1
                if counts[p] == 2:
                    bad += 1
        while bad > 0:
            for p in (2, 3, 5, 7):
                if nums[left] % p == 0:
                    if counts[p] == 2:
                        bad -= 1
                    counts[p] -= 1
            left += 1
        if right - left + 1 > ans:
            ans = right - left + 1
    return max(ans, min(n, 2))


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n, m):
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % m)
    return seed, nums


def main():
    shown = [
        max_length([1, 2, 1, 2, 1, 1, 1]),
        max_length([2, 3, 4, 5, 6]),
        max_length([1, 2, 3, 1, 4, 5, 1]),
        max_length([]),
        max_length([7]),
        max_length([6, 6]),
        max_length([10, 10, 10]),
        max_length([1, 1, 1, 1]),
        max_length([2, 3, 4]),
        max_length([4, 9, 5, 7]),
        max_length([6, 10, 15]),
        max_length([8, 9, 5, 7, 1, 1]),
        max_length([2, 4, 3, 5]),
        max_length([1, 10, 1]),
        max_length([9, 10, 7]),
        max_length([2, 2, 3, 5, 7]),
        max_length([1, 2, 1, 2, 1]),
        max_length([6, 6, 6]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 400 elements repeating
    # [1, 2, 1, 3, 1, 5, 1, 7], answer 9.
    pattern = [1, 2, 1, 3, 1, 5, 1, 7]
    big = [pattern[i % 8] for i in range(400)]
    print(f"big case: {max_length(big)}")
    # 2000 random cases: length 2..13, values from
    # 1..=m for m in 1..10.
    seed = 3411
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 10
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, max_length(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
