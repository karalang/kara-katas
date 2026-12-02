# LeetCode #2913: Subarrays Distinct Element Sum of Squares I -- the
# Python mirror of the ★ arm (counts.kara): each start grows its subarray,
# a table marking the numbers seen.


def sum_counts(nums):
    n = len(nums)
    total = 0
    for i in range(n):
        seen = [False] * 101
        distinct = 0
        for j in range(i, n):
            if not seen[nums[j]]:
                seen[nums[j]] = True
                distinct += 1
            total += distinct * distinct
    return total


seed = 2913


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(sum_counts([1, 2, 1]), sum_counts([1, 1]))
    print(sum_counts(list(range(1, 101))), sum_counts([7] * 100))
    total = check = 0
    for _ in range(1000):
        n = 1 + next_random() % 100
        top = 1 + next_random() % 100
        nums = [1 + next_random() % top for _ in range(n)]
        s = sum_counts(nums)
        total += s
        check = (check * 31 + s) % 1000000007
    print(f"1000 random cases: sums total {total}, checksum {check}")


main()
