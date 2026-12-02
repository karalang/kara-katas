# LeetCode #1898: Maximum Number of Removable Characters --
# the ★ arm in Python


def maximum_removals(s, p, removable):
    turn = [len(removable)] * len(s)
    for i, r in enumerate(removable):
        turn[r] = i

    def keeps(k):
        j = 0
        for i in range(len(s)):
            if j < len(p) and turn[i] >= k and s[i] == p[j]:
                j += 1
        return j == len(p)

    lo, hi = 0, len(removable)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if keeps(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def shuffled(n, seed):
    v = list(range(n))
    for i in range(n - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        v[i], v[j] = v[j], v[i]
    return v


def main():
    print(f"{maximum_removals('abcacb', 'ab', [3, 1, 0])} {maximum_removals('abcbddddd', 'abcd', [3, 2, 1, 4, 5, 6])} {maximum_removals('abcab', 'abc', [0, 1, 2, 3, 4])}")
    edges = [("abc", "abc", []), ("abc", "abc", [0, 1]), ("axbxc", "abc", [1, 3, 0]), ("aaaa", "a", [0, 1, 2]), ("ab", "b", [0]), ("ba", "a", [1, 0]), ("abab", "ab", [0, 1, 2])]
    print(" ".join(str(maximum_removals(*e)) for e in edges))
    seed = [1898]
    first = maximum_removals("a" * 100000, "a" * 50000, list(range(99999)))
    order = shuffled(99999, seed)
    order.pop()
    second = maximum_removals("abc" * 33333, "abc", order)
    s = "".join("a" if next_random(seed) % 2 == 0 else "b" for _ in range(100000))
    p = "".join(s[i * 1000] for i in range(100))
    order = shuffled(100000, seed)
    order.pop()
    third = maximum_removals(s, p, order)
    print(f"the most: {first} {second} {third}")
    every = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        s = "".join("a" if next_random(seed) % 2 == 0 else "b" for _ in range(n))
        p = "".join(s[i] for i in range(n) if next_random(seed) % 2 == 0)
        if p == "":
            i = next_random(seed) % n
            p = s[i]
        order = shuffled(n, seed)
        m = next_random(seed) % n
        order = order[:m]
        k = maximum_removals(s, p, order)
        if k == m:
            every += 1
        check = (check * 31 + k) % 1000000007
    print(f"3000 random cases: {every} with every removal made, checksum {check}")


main()
