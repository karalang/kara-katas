# LeetCode #2537: Count the Number of Good Subarrays -- Python mirror of
# the ★ arm (good.kara): a sliding window over a count of each value.


def count_good(nums, k):
    counts = {}
    pairs = 0
    left = 0
    good = 0
    for x in nums:
        c = counts.get(x, 0)
        pairs += c
        counts[x] = c + 1
        while pairs >= k:
            y = nums[left]
            counts[y] -= 1
            pairs -= counts[y]
            left += 1
        good += left
    return good


seed = 2537


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    fixed = [
        ([1, 1, 1, 1, 1], 10),
        ([3, 1, 4, 3, 2, 2, 4], 2),
        ([1], 1),
        ([1, 1], 1),
        ([1, 2, 3], 1),
        ([7, 7, 7, 7, 7, 7], 1),
        ([5, 5, 5, 5], 1000000000),
        ([2, 1, 2, 1, 2, 1], 3),
    ]
    for nums, k in fixed:
        print(f"{nums} k = {k} -> {count_good(nums, k)}")
    for count, most, values, most_k in [(2000, 12, 3, 6), (20, 1500, 40, 3000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most + 1
            pick = next_random() % values + 1
            nums = [next_random() % pick + 1 for _ in range(n)]
            k = next_random() % most_k + 1
            answer = count_good(nums, k)
            total += answer
            check = (check * 31 + answer + 1) % 1000000007
        print(f"{count} random arrays of up to {most} values: total {total}, checksum {check}")


main()
