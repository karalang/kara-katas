#!/usr/bin/env python3
# LeetCode #2505: Bitwise OR of All Subsequence Sums --
# Python mirror of the star arm: count the set bits per
# position, then scan upward letting every pair of tokens at
# bit b carry one token to bit b + 1; bit b is in the answer
# exactly when its count is positive at its turn.


def subsequence_sum_or(nums):
    counts = [0] * 64
    for x in nums:
        v = x
        while v != 0:
            counts[(v & -v).bit_length() - 1] += 1
            v &= v - 1
    ans = 0
    for bit in range(63):
        if counts[bit] > 0:
            ans |= 1 << bit
        counts[bit + 1] += counts[bit] // 2
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(r % 16)
    return seed, nums


def main():
    shown = [
        subsequence_sum_or([2,1,0,3]),
        subsequence_sum_or([0,0,0]),
        subsequence_sum_or([0]),
        subsequence_sum_or([1]),
        subsequence_sum_or([5]),
        subsequence_sum_or([]),
        subsequence_sum_or([1,1]),
        subsequence_sum_or([2,2]),
        subsequence_sum_or([3,3]),
        subsequence_sum_or([1,2,4]),
        subsequence_sum_or([8,8,8]),
        subsequence_sum_or([1000000000]),
        subsequence_sum_or([999999999]),
        subsequence_sum_or([1000000000,1000000000]),
        subsequence_sum_or([536870912,536870912]),
        subsequence_sum_or([1,2,3,4,5,6,7,8]),
        subsequence_sum_or([10,20,30,40]),
        subsequence_sum_or([7,7,7,7]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 0..6 over {0, 1, 2, 3}
    # (base-4 codes) -- 5461 combos
    check = 0
    total = 0
    for n in range(0, 7):
        for code in range(4 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append(rest % 4)
                rest //= 4
            got = subsequence_sum_or(nums)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 5461 combos, answer-sum {total}, checksum {check}")
    seed = 2505
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        got = subsequence_sum_or(nums)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: answer-sum {total}, checksum {check}")


if __name__ == "__main__":
    main()
