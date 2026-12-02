# LeetCode #2552: Count Increasing Quadruplets -- Python twin of
# bench/quads.kara: the ★ arm, a count of triples ending at each j,
# closed by each new index above it in value.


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


perms = [permutation(4000) for _ in range(3)]
n = len(perms)
check = 0
for p in range(3):
    start = check % n
    for i in range(n):
        a = count_quadruplets(perms[(start + i) % n])
        check = (check * 31 + a % 1000000007 + p) % 1000000007
print(f"3 passes over 3 permutations of 4000 values: checksum {check}")
