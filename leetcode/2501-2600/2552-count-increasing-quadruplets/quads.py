# LeetCode #2552: Count Increasing Quadruplets -- Python mirror of the ★
# arm (quads.kara): a count of triples ending at each j, closed by each
# new index above it in value.


def count_quadruplets(nums):
    n = len(nums)
    ways = [0] * n
    total = 0
    for k in range(n):
        smaller = 0
        for j in range(k):
            if nums[j] < nums[k]:
                smaller += 1
                total += ways[j]
            else:
                ways[j] += smaller
    return total


seed = 2552


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def permutation(n):
    p = list(range(1, n + 1))
    for i in range(n - 1, 0, -1):
        j = next_random() % (i + 1)
        p[i], p[j] = p[j], p[i]
    return p


fixed = [
    [1, 3, 2, 4, 5],
    [1, 2, 3, 4],
    [1, 3, 2, 4],
    [4, 3, 2, 1],
    [2, 5, 3, 1, 4, 6, 8, 7],
    [1, 4, 2, 5, 3, 6, 7, 8],
]
for nums in fixed:
    print(f"[{', '.join(map(str, nums))}] -> {count_quadruplets(nums)}")
for count, most in [(2000, 8), (20, 60)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % (most - 3) + 4
        nums = permutation(n)
        answer = count_quadruplets(nums)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} permutations of up to {most} values: total {total}, checksum {check}")
