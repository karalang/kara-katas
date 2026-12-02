# LeetCode #2962: Count Subarrays Where Max Element Appears at Least K
# Times -- Python mirror of maxk.kara (★): a sliding window over the
# whole array's maximum.


def count_subarrays(nums, k):
    top = max(nums, default=0)
    seen = left = count = 0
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
    count, rounds = 2000, 5
    cases = []
    for _ in range(count):
        nums = [1 + next_random() % 50 for _ in range(1000)]
        k = 1 + next_random() % 20
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + count_subarrays(nums, k) + rnd) % 1000000007
    print(f"{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}")


main()
