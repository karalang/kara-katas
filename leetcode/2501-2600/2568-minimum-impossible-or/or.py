# LeetCode #2568: Minimum Impossible OR -- Python mirror of the ★ arm: a
# power of two can only be an OR of itself, so the answer is the least
# power of two missing from a set of the numbers.


def min_impossible_or(nums):
    present = set(nums)
    p = 1
    while p in present:
        p *= 2
    return p


seed = 2568


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


fixed = [
    [2, 1],
    [5, 3, 2],
    [1],
    [1, 2, 4, 8, 16, 32],
    [3, 5, 6, 7],
    [1, 4],
    [1, 2, 3, 4, 1024],
    [1, 2, 8, 1000000000],
]
for nums in fixed:
    print(f"[{', '.join(map(str, nums))}] -> {min_impossible_or(nums)}")
for count, most, bits in [(2000, 12, 5), (20, 2000, 11)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        nums = []
        for _ in range(n):
            if next_random() % 2 == 0:
                nums.append(1 << (next_random() % bits))
            else:
                nums.append(next_random() % (1 << bits) + 1)
        answer = min_impossible_or(nums)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")
