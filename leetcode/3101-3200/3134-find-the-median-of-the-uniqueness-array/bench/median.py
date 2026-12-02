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
    tops = [10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000, 100000]
    n = 100000
    arrays = []
    for top in tops:
        nums = []
        for _ in range(n):
            a = next_random()
            b = next_random()
            nums.append(1 + (a * 32768 + b) % top)
        arrays.append(nums)
    check = 0
    for nums in arrays:
        check = (check * 31 + median_of_uniqueness_array(nums)) % 1000000007
    print(f"10 arrays of {n} values: checksum {check}")


main()
