# LeetCode #2958: Length of Longest Subarray With at Most K Frequency --
# mirror of good.kara (★): a sliding window with a dict of counts, the
# left end moving in while the newest number is over k.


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
    print(f"{max_subarray_length([1, 2, 3, 1, 2, 3, 1, 2], 2)} {max_subarray_length([1, 2, 1, 2, 1, 2, 1, 2], 1)} {max_subarray_length([5, 5, 5, 5, 5, 5, 5], 4)}")
    small = [1 + next_random() % 1000 for _ in range(100000)]
    wide = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(100000)]
    print(f"{max_subarray_length(small, 3)} {max_subarray_length(wide, 1)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        top = [3, 10, 1000000000][next_random() % 3]
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        k = 1 + next_random() % n
        longest = max_subarray_length(nums, k)
        total += longest
        check = (check * 31 + longest) % 1000000007
    print(f"20000 random cases: {total} long, checksum {check}")


main()
