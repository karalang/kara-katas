# LeetCode #3134 -- the ★ arm's mirror: the median is the least k with
# more than (total - 1)/2 subarrays of at most k distinct values, those
# counted with a sliding window over a dict of counts, k found by binary
# search.


def at_most(nums, k):
    counts = {}
    count = 0
    start = 0
    for end, v in enumerate(nums):
        counts[v] = counts.get(v, 0) + 1
        while len(counts) > k:
            gone = nums[start]
            left = counts[gone] - 1
            if left == 0:
                del counts[gone]
            else:
                counts[gone] = left
            start += 1
        count += end - start + 1
    return count


def median_of_uniqueness_array(nums):
    n = len(nums)
    place = (n * (n + 1) // 2 - 1) // 2
    low, high = 1, n
    while low < high:
        mid = (low + high) // 2
        if at_most(nums, mid) > place:
            high = mid
        else:
            low = mid + 1
    return low


seed = 3134


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{median_of_uniqueness_array([1, 2, 3])} {median_of_uniqueness_array([3, 4, 3, 4, 5])} {median_of_uniqueness_array([4, 3, 5, 4])}")
    long = [1 + next_random() % 300 for _ in range(2000)]
    print(f"{median_of_uniqueness_array(long)}")
    tops = [1, 2, 5, 30]
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 30
        top = tops[next_random() % 4]
        nums = [1 + next_random() % top for _ in range(n)]
        median = median_of_uniqueness_array(nums)
        total += median
        check = (check * 31 + median) % 1000000007
    print(f"2000 random arrays: median sum {total}, checksum {check}")


main()
