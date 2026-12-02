# LeetCode #1920: Build Array from Permutation -- bench: the ★ arm over 20
# permutations of 1000 places built once, 500000 calls


def build_array(nums):
    return [nums[x] for x in nums]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def permutation(seed, n):
    p = list(range(n))
    for i in range(n - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        p[i], p[j] = p[j], p[i]
    return p


def main():
    seed = [1920]
    perms = [permutation(seed, 1000) for _ in range(20)]
    check = 0
    for i in range(500000):
        ans = build_array(perms[(check + i) % 20])
        check = (check * 31 + ans[check % 1000] + len(ans)) % 1000000007
    print(f"500000 calls: checksum {check}")


main()
