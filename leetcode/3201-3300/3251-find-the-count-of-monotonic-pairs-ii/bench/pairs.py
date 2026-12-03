# LeetCode #3251 benchmark -- the one-row DP over arr1's value, updated
# in place, as in pairs.kara.

MOD = 1000000007
seed = 3251


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def count_of_pairs(nums):
    m = max(nums)
    dp = [1 if j <= nums[0] else 0 for j in range(m + 1)]
    for i in range(1, len(nums)):
        for j in range(1, m + 1):
            dp[j] = (dp[j] + dp[j - 1]) % MOD
        rise = max(nums[i] - nums[i - 1], 0)
        for j in range(m, -1, -1):
            dp[j] = 0 if j > nums[i] or j < rise else dp[j - rise]
    total = 0
    for ways in dp:
        total = (total + ways) % MOD
    return total


def main():
    # 16 arrays of 2000 values from 1 to 1000, the constraints' most,
    # each starting at 1000 and falling by one at random about every 3
    # steps, never below 1, so that no count is 0; all drawn before any
    # is counted
    arrays = []
    for _ in range(16):
        nums = [1000]
        while len(nums) < 2000:
            nums.append(max(nums[-1] - (1 if next_random() % 3 == 0 else 0), 1))
        arrays.append(nums)
    total = check = 0
    for nums in arrays:
        ways = count_of_pairs(nums)
        total = (total + ways) % 1000000007
        check = (check * 31 + ways) % 1000000007
    print(f"16 arrays of 2000 values: ways sum {total}, checksum {check}")


main()
