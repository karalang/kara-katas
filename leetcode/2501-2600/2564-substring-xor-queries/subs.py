# LeetCode #2564: Substring XOR Queries -- Python mirror of the ★ arm:
# the substrings of up to 30 bits from each start read once, each value
# mapped to its first shortest place (a lone 0 for zero), then each query
# looks up `first ^ second`.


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
            value = value * 2 + (ord(s[j]) - ord('0'))
            if value not in first:
                first[value] = (i, j)
    return [list(first.get(a ^ b, (-1, -1))) for a, b in queries]


seed = 2564


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(rows):
    return '[' + ', '.join('[' + ', '.join(map(str, r)) + ']' for r in rows) + ']'


fixed = [
    ("101101", [[0, 5], [1, 2]]),
    ("0101", [[12, 8]]),
    ("1", [[4, 5]]),
    ("0", [[0, 0], [1, 1], [3, 1]]),
    ("000111", [[0, 7], [5, 3], [0, 0], [1, 0]]),
    ("1001", [[9, 0], [0, 9], [1, 0]]),
    ("111111111111111111111111111111", [[536870911, 536870912], [1, 0]]),
]
for s, queries in fixed:
    print(f"{s}, {show(queries)} -> {show(substring_xor_queries(s, queries))}")
for count, most, queries, top in [(2000, 20, 6, 64), (20, 1000, 50, 1024)]:
    found = 0
    total = 0
    check = 0
    for c in range(count):
        n = next_random() % most + 1
        ones = 2 if c % 2 == 0 else 4
        s = ''.join('1' if next_random() % ones == 0 else '0' for _ in range(n))
        q = next_random() % queries + 1 if queries == 6 else queries
        qs = []
        for _ in range(q):
            a = next_random() % top
            qs.append([a, next_random() % top])
        for l, r in substring_xor_queries(s, qs):
            if l >= 0:
                found += 1
                total += r - l + 1
            check = (check * 31 + (l + 1) * 7 + r + 1) % 1000000007
    print(f"{count} strings of up to {most} bits: {found} found, total length {total}, checksum {check}")
