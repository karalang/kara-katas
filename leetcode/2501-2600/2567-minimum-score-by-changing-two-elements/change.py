# LeetCode #2567: Minimum Score by Changing Two Elements -- Python mirror
# of the ★ arm: sort, and the least spread left after changing the two
# smallest, the two largest, or one of each.


def minimize_sum(nums):
    a = sorted(nums)
    n = len(a)
    return min(a[n - 1] - a[2], a[n - 3] - a[0], a[n - 2] - a[1])


seed = 2567


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    hi = next_random()
    return hi * 32768 + next_random()


fixed = [
    [1, 4, 7, 8, 5],
    [1, 4, 3],
    [5, 5, 5],
    [1, 100, 1000, 10000],
    [1, 1000000000, 1],
    [3, 1, 2, 10, 20, 30],
    [7, 1, 9, 4, 4, 4, 100],
]
for nums in fixed:
    print(f"[{', '.join(map(str, nums))}] -> {minimize_sum(nums)}")
for count, most, top in [(2000, 12, 50), (20, 100, 1000000000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % (most - 2) + 3
        nums = [wide_random() % top + 1 for _ in range(n)]
        answer = minimize_sum(nums)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")
