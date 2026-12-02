# LeetCode #1960: Maximum Product of the Length of Two Palindromic Substrings -- the ★ arm in Python


def max_product(s):
    b = s.encode()
    n = len(b)
    reach = [0] * n
    lo, hi = 0, -1
    for i in range(n):
        k = 1 if i > hi else min(reach[lo + hi - i], hi - i + 1)
        while i - k >= 0 and i + k < n and b[i - k] == b[i + k]:
            k += 1
        reach[i] = k
        if i + k - 1 > hi:
            lo, hi = i - k + 1, i + k - 1
    ending = [1] * n
    starting = [1] * n
    for c in range(n):
        e = c + reach[c] - 1
        ending[e] = max(ending[e], 2 * reach[c] - 1)
        st = c - reach[c] + 1
        starting[st] = max(starting[st], 2 * reach[c] - 1)
    for i in range(n - 2, -1, -1):
        ending[i] = max(ending[i], ending[i + 1] - 2)
    for i in range(1, n):
        starting[i] = max(starting[i], starting[i - 1] - 2)
    for i in range(1, n):
        ending[i] = max(ending[i], ending[i - 1])
    for i in range(n - 2, -1, -1):
        starting[i] = max(starting[i], starting[i + 1])
    best = 0
    for cut in range(n - 1):
        best = max(best, ending[cut] * starting[cut + 1])
    return best


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_letters(n, k):
    return "".join(chr(ord("a") + next_random() % k) for _ in range(n))


def main():
    global seed
    m = max_product
    print(m("ababbb"), m("zaaaxbbby"))
    print(m("ab"), m("aaa"), m("aaaa"), m("racecarxlevel"), m("aaaaaaa"), m("xabcdcbay"))
    seed = 1960
    one = "a" * 100000
    pairs = "ab" * 50000
    three = random_letters(100000, 3)
    allx = random_letters(100000, 26)
    print(f"the most: {m(one)} {m(pairs)} {m(three)} {m(allx)}")
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 13
        k = 1 + next_random() % 3
        s = random_letters(n, k)
        check = (check * 31 + m(s)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
