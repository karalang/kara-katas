# LeetCode #2540: Minimum Common Value -- Python twin of bench/common.kara:
# the ★ arm, two pointers, the smaller value passed.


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


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


cases = []
for _ in range(40):
    a = []
    b = []
    for _ in range(100000):
        a.append(wide_random() % 500000000 * 2 + 2)
        b.append(wide_random() % 500000000 * 2 + 1)
    shared = wide_random() % 1000000000 + 1
    a.append(shared)
    b.append(shared)
    a.sort()
    b.sort()
    cases.append((a, b))
check = 0
for p in range(10):
    start = check % 40
    for i in range(40):
        a, b = cases[(start + i) % 40]
        check = (check * 131 + get_common(a, b) + p) % 1000000007
print(f"10 passes over 40 pairs of 100001 values: checksum {check}")
