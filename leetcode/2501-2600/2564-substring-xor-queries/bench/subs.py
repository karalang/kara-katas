# LeetCode #2564 bench, Python: the ★ arm (every value of up to 30 bits
# mapped to its first shortest place, then each query looked up) over 20
# strings of 5000 bits, 10 passes.


def substring_xor_queries(s, queries):
    n = len(s)
    first = {}
    for i in range(n):
        if s[i] == '0':
            if 0 not in first:
                first[0] = (i, i)
            continue
        value = 0
        for j in range(i, min(n, i + 30)):
            value = value * 2 + (ord(s[j]) - 48)
            if value not in first:
                first[value] = (i, j)
    return [first.get(a ^ b, (-1, -1)) for a, b in queries]


seed = 2564


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    hi = next_random()
    return hi * 32768 + next_random()


strings = [['1' if next_random() % 2 == 0 else '0' for _ in range(5000)] for _ in range(20)]
n = len(strings)
check = 0
for p in range(10):
    for bits in strings:
        at = next_random() % 5000
        bits[at] = '1' if bits[at] == '0' else '0'
    start = check % n
    for i in range(n):
        qs = []
        for _ in range(100):
            a = wide_random() % 1048576
            qs.append((a, wide_random() % 1048576))
        s = ''.join(strings[(start + i) % n])
        for l, r in substring_xor_queries(s, qs):
            check = (check * 31 + (l + 1) * 7 + r + 1 + p) % 1000000007
print(f"10 passes over 20 strings of 5000 bits: checksum {check}")
