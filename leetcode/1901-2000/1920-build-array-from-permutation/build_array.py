# LeetCode #1920: Build Array from Permutation --
# the ★ arm in Python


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


def fold(check, xs):
    c = check
    for x in xs:
        c = (c * 31 + x + 1) % 1000000007
    return c


def main():
    print(f"{build_array([0, 2, 1, 5, 3, 4])} {build_array([5, 0, 1, 2, 3, 4])}")
    edges = [[0], [1, 0], [0, 1, 2, 3], [4, 3, 2, 1, 0], [1, 2, 0]]
    print(" ".join(str(build_array(e)) for e in edges))
    seed = [1920]
    wild = permutation(seed, 1000)
    order = list(range(1000))
    nxt = [(i + 1) % 1000 for i in range(1000)]
    print(f"the most: {fold(0, build_array(wild))} {fold(0, build_array(order))} {fold(0, build_array(nxt))}")
    fixed = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        p = permutation(seed, n)
        ans = build_array(p)
        if all(ans[i] == i for i in range(n)):
            fixed += 1
        check = fold(check, ans)
    print(f"3000 random cases: {fixed} whose square is in order, checksum {check}")


main()
