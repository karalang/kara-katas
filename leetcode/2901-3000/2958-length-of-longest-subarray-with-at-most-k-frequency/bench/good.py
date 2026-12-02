# LeetCode #2958: Length of Longest Subarray With at Most K Frequency --
# Python mirror of good.kara (★): a sliding window with a dict of
# counts, the left end moving in while the newest number is over k.


def max_subarray_length(nums, k):
    counts = {}
    left = 0
    best = 0
    for right, x in enumerate(nums):
        counts[x] = counts.get(x, 0) + 1
        while counts[x] > k:
            counts[nums[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


seed = 2958


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 60, 3
    cases = []
    for _ in range(count):
        nums = [1 + next_random() % 1000 for _ in range(100000)]
        k = 1 + next_random() % 5
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + max_subarray_length(nums, k) + rnd) % 1000000007
    print(f"{count} arrays of 100000 numbers, {rounds} rounds: checksum {check}")


main()
