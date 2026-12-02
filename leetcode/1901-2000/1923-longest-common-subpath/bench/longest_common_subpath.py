# LeetCode #1923: Longest Common Subpath -- bench: the ★ arm over 20
# inputs of 4 paths of 25000 cities built once, 30 calls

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


def make_input(seed):
    planted = 100 + next_random(seed) % 2000
    stretch = walk(seed, planted, 50000, 50000)
    paths = []
    for _ in range(4):
        p = walk(seed, 25000, 0, 50000)
        at = next_random(seed) % (25000 - planted)
        for k in range(planted):
            p[at + k] = stretch[k]
        paths.append(p)
    return paths


def main():
    seed = [1923]
    inputs = [make_input(seed) for _ in range(20)]
    check = 0
    for i in range(30):
        got = longest_common_subpath(100000, inputs[(check + i) % 20])
        check = (check * 31 + got) % 1000000007
    print(f"30 calls: checksum {check}")


main()
