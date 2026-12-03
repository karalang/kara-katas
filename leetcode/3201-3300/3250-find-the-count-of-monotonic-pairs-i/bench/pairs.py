# LeetCode #3250 benchmark -- the prefix-sum DP over arr1's value, as
# in pairs.kara.

MOD = 1000000007
seed = 3250


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def count_of_pairs(nums):
    m = max(nums)
    dp = [1 if j <= nums[0] else 0 for j in range(m + 1)]
    for i in range(1, len(nums)):
        prefix = [0] * (m + 2)
        for j in range(m + 1):
            prefix[j + 1] = (prefix[j] + dp[j]) % MOD
        rise = max(nums[i] - nums[i - 1], 0)
        for j in range(m + 1):
            dp[j] = 0 if j > nums[i] or j < rise else prefix[j - rise + 1]
    total = 0
    for ways in dp:
        total = (total + ways) % MOD
    return total


def main():
    # 300 arrays of 2000 values from 1 to 50, the constraints' most, each
    # starting at 50 and falling by one at random about every 50 steps,
    # never below 1, so that no array is without pairs; all drawn before
    # any is counted
    arrays = []
    for _ in range(300):
        nums = [50]
        while len(nums) < 2000:
            nums.append(max(nums[-1] - (1 if next_random() % 50 == 0 else 0), 1))
        arrays.append(nums)
    total = check = 0
    for nums in arrays:
        ways = count_of_pairs(nums)
        total = (total + ways) % 1000000007
        check = (check * 31 + ways) % 1000000007
    print(f"300 arrays of 2000 values: ways sum {total}, checksum {check}")


main()
