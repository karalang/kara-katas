# LeetCode #3351 -- the bench, in Python, the same as good.kara: count and
# total of the good subsequences ending in each value, a value v at
# index v + 1; x adds c = count[x - 1] + count[x + 1] + 1 of them,
# summing to total[x - 1] + total[x + 1] + x * c.
MOD = 1000000007


def sum_of_good_subsequences(nums):
    top = max(nums)
    count = [0] * (top + 3)
    total = [0] * (top + 3)
    for x in nums:
        at = x + 1
        c = (count[at - 1] + count[at + 1] + 1) % MOD
        s = (total[at - 1] + total[at + 1] + x * c) % MOD
        count[at] = (count[at] + c) % MOD
        total[at] = (total[at] + s) % MOD
    return sum(total) % MOD


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 60 arrays of 100000 values, the constraints' most, all drawn before
    # any is answered: walks that step up or down by 1 and stay in 0 to
    # 10^5, from a start drawn up to 10^5
    seed = [3351]
    arrays = []
    for _ in range(60):
        nums = [next_random(seed) * 3 % 100001]
        for i in range(1, 100000):
            step = 1 if next_random(seed) % 2 == 0 else -1
            nums.append(max(0, min(100000, nums[i - 1] + step)))
        arrays.append(nums)
    total = 0
    check = 0
    for nums in arrays:
        s = sum_of_good_subsequences(nums)
        total += s
        check = (check * 31 + s) % 1000000007
    print(f"{len(arrays)} arrays of 100000 values: sum {total}, checksum {check}")


main()
