# LeetCode #2962: Count Subarrays Where Max Element Appears at Least K
# Times -- mirror of maxk.kara (★): a sliding window over the maximum,
# every start before the left end counted at each right end.


def count_subarrays(nums, k):
    top = max(nums)
    seen = 0
    left = 0
    count = 0
    for right in range(len(nums)):
        if nums[right] == top:
            seen += 1
        while seen >= k:
            if nums[left] == top:
                seen -= 1
            left += 1
        count += left
    return count


seed = 2962


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{count_subarrays([1, 3, 2, 3, 3], 2)} {count_subarrays([1, 4, 2, 1], 3)}")
    tens = [1 + next_random() % 10 for _ in range(100000)]
    flat = [7] * 100000
    print(f"{count_subarrays(tens, 1000)} {count_subarrays(flat, 1)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        top = [3, 10, 1000000][next_random() % 3]
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        k = 1 + next_random() % 4
        found = count_subarrays(nums, k)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"20000 random cases: {total} subarrays, checksum {check}")


main()
