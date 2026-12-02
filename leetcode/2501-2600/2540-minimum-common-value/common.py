# LeetCode #2540: Minimum Common Value -- Python mirror of the ★ arm
# (common.kara): two pointers, the smaller value moved past.


def get_common(a, b):
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            return a[i]
        if a[i] < b[j]:
            i += 1
        else:
            j += 1
    return -1


seed = 2540


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def sorted_values(n, top):
    vals = []
    for _ in range(n):
        x = next_random()
        vals.append((x * 32768 + next_random()) % top + 1)
    return sorted(vals)


def show(v):
    return "[" + ", ".join(map(str, v)) + "]"


fixed = [
    ([1, 2, 3], [2, 4]),
    ([1, 2, 3, 6], [2, 3, 4, 5]),
    ([1, 3, 5], [2, 4, 6]),
    ([7], [7]),
    ([1, 1, 1, 9], [9, 9]),
    ([5, 6], [1, 2, 3, 4, 5]),
    ([1000000000], [1, 1000000000]),
]
for a, b in fixed:
    print(f"{show(a)} and {show(b)} -> {get_common(a, b)}")
for count, most, top in [(2000, 8, 12), (20, 1000, 1000000), (20, 1000, 10000)]:
    found = total = check = 0
    for _ in range(count):
        n = next_random() % most + 1
        m = next_random() % most + 1
        a = sorted_values(n, top)
        b = sorted_values(m, top)
        ans = get_common(a, b)
        if ans >= 0:
            found += 1
            total += ans
        check = (check * 31 + ans + 2) % 1000000007
    print(f"{count} pairs of up to {most} values to {top}: {found} with a common value, sum {total}, checksum {check}")
