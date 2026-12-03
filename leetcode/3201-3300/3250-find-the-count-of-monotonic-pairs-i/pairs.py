# LeetCode #3250 -- the prefix-sum DP over arr1's value, as in pairs.kara.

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
    for nums in [[2, 3, 2], [5, 5, 5, 5], [50], [1, 3, 5, 2]]:
        print(count_of_pairs(nums))
    flat = [50] * 2000
    random = [1 + next_random() % 50 for _ in range(2000)]
    stairs = [1 + i // 41 for i in range(2000)]
    falling = [50 - i // 41 for i in range(2000)]
    print(f"{count_of_pairs(flat)} {count_of_pairs(random)} {count_of_pairs(stairs)} {count_of_pairs(falling)}")
    total = check = 0
    for _ in range(3000):
        n = 1 + next_random() % 30
        nums = [1 + next_random() % 50]
        while len(nums) < n:
            last = nums[-1]
            nums.append(min(max(last + next_random() % 11 - 5, 1), 50))
        ways = count_of_pairs(nums)
        total = (total + ways) % 1000000007
        check = (check * 31 + ways) % 1000000007
    print(f"3000 random arrays: ways sum {total}, checksum {check}")


main()
