# LeetCode #3392 -- mirrors bench/three.kara: every run of three values,
# kept when twice the sum of the first and third equals the middle one.


def count_subarrays(nums):
    return sum(1 for i in range(len(nums) - 2) if 2 * (nums[i] + nums[i + 2]) == nums[i + 1])


# ---- the bench --------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100 values, the constraints' most, from -4 to 4 so that triples
    # count often, drawn once; then 800000 rounds, the r-th setting one
    # value afresh and answering
    seed = [3392]
    n = 100
    nums = [next_random(seed) % 9 - 4 for _ in range(n)]
    total = 0
    check = 0
    for r in range(800000):
        nums[r * 7919 % n] = next_random(seed) % 9 - 4
        got = count_subarrays(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"800000 rounds over 100 values: sum {total}, checksum {check}")


main()
