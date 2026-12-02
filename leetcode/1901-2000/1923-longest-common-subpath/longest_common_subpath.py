# LeetCode #1923: Longest Common Subpath --
# the ★ arm in Python

BASE1 = 100003
MOD1 = 1000000007
BASE2 = 100019
MOD2 = 998244353


def window_keys(path, length):
    keys = []
    h1 = h2 = 0
    top1 = pow(BASE1, length, MOD1)
    top2 = pow(BASE2, length, MOD2)
    for i, c in enumerate(path):
        h1 = (h1 * BASE1 + c + 1) % MOD1
        h2 = (h2 * BASE2 + c + 1) % MOD2
        if i >= length:
            h1 = (h1 - (path[i - length] + 1) * top1) % MOD1
            h2 = (h2 - (path[i - length] + 1) * top2) % MOD2
        if i + 1 >= length:
            keys.append(h1 * MOD2 + h2)
    return keys


def shared(paths, length):
    common = set(window_keys(paths[0], length))
    for p in paths[1:]:
        common = {k for k in window_keys(p, length) if k in common}
        if not common:
            return False
    return True


def longest_common_subpath(n, paths):
    low, high = 0, min(len(p) for p in paths)
    while low < high:
        mid = (low + high + 1) // 2
        if shared(paths, mid):
            low = mid
        else:
            high = mid - 1
    return low


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def walk(seed, length, low, count):
    p = []
    city = next_random(seed) % count
    for _ in range(length):
        p.append(low + city)
        city = (city + 1 + next_random(seed) % (count - 1)) % count
    return p


def main():
    one = longest_common_subpath(5, [[0, 1, 2, 3, 4], [2, 3, 4], [4, 0, 1, 2, 3]])
    two = longest_common_subpath(3, [[0], [1], [2]])
    three = longest_common_subpath(5, [[0, 1, 2, 3, 4], [4, 3, 2, 1, 0]])
    print(f"{one} {two} {three}")
    edges = [
        (3, [[0, 1, 2]]),
        (3, [[2, 0, 1], [2, 0, 1]]),
        (2, [[0, 1, 0, 1, 0], [1, 0, 1]]),
        (6, [[5, 4, 0, 1, 2], [0, 1, 2, 3]]),
        (5, [[0, 1, 3, 0, 1, 2, 4], [4, 0, 1, 2, 3, 0, 1]]),
    ]
    print(" ".join(str(longest_common_subpath(n, p)) for n, p in edges))
    seed = [1923]
    a = walk(seed, 50000, 0, 50000)
    b = walk(seed, 50000, 0, 50000)
    stretch = walk(seed, 1000, 50000, 50000)
    for k in range(1000):
        a[17000 + k] = stretch[k]
        b[31000 + k] = stretch[k]
    ones = [[7] for _ in range(100000)]
    long = [i % 1000 for i in range(100000)]
    print(f"the most: {longest_common_subpath(100000, [a, b])} {longest_common_subpath(100000, ones)} {longest_common_subpath(100000, [long])}")
    zero = 0
    check = 0
    for _ in range(3000):
        m = 1 + next_random(seed) % 4
        paths = []
        for _ in range(m):
            length = 1 + next_random(seed) % 8
            paths.append(walk(seed, length, 0, 3))
        got = longest_common_subpath(3, paths)
        if got == 0:
            zero += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {zero} sharing no city, checksum {check}")


main()
