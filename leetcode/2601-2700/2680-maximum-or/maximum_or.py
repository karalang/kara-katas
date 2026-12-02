# LeetCode #2680: Maximum OR -- the mirror of maximum_or.kara. All k
# doublings go to one number; with the OR of the numbers before each place
# and the OR of those after it, every place is tried as that number.


def maximum_or(nums, k):
    n = len(nums)
    after = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        after[i] = after[i + 1] | nums[i]
    before = 0
    best = 0
    for i in range(n):
        best = max(best, before | (nums[i] << k) | after[i + 1])
        before |= nums[i]
    return best


seed = 2680


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        ([12, 9], 1),
        ([8, 1, 2], 2),
        ([1], 15),
        ([1, 1, 1], 1),
        ([6, 5, 3], 2),
        ([1000000000, 999999999], 15),
    ]
    for nums, k in fixed:
        print(f"{show(nums)} {k} -> {maximum_or(nums, k)}")
    for count, most, top, most_k in [(2000, 8, 64, 4), (3, 2000, 1000000000, 15)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            k = most_k if count == 3 else next_random() % most_k + 1
            nums = [(next_random() * 32768 + next_random()) % top + 1 for _ in range(n)]
            a = maximum_or(nums, k)
            total += a
            check = (check * 1009 + a) % 1000000007
        print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")


main()
