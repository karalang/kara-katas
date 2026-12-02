# LeetCode #1960 bench: ten strings of 10^5 letters built once, five
# from two letters and five from three, then 100 calls of the ★ arm, each
# on the string the checksum so far picks.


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


seed = 1960


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


strings = []
for k in range(10):
    strings.append("".join(chr(ord("a") + next_random() % (2 + k % 2)) for _ in range(100000)))
check = 0
for _ in range(100):
    check = (check * 31 + max_product(strings[check % 10])) % 1000000007
print(f"100 calls: checksum {check}")
