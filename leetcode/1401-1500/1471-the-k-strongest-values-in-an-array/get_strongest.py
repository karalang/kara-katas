# LeetCode #1471: The k Strongest Values in an Array -- Python mirror of
# get_strongest.kara


def get_strongest(arr, k):
    s = sorted(arr)
    m = s[(len(s) - 1) // 2]
    lo, hi = 0, len(s) - 1
    out = []
    while len(out) < k:
        if m - s[lo] > s[hi] - m:
            out.append(s[lo])
            lo += 1
        else:
            out.append(s[hi])
            hi -= 1
    return out


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n, top):
    return [next_random() % (2 * top + 1) - top for _ in range(n)]


def show(v):
    return "[" + ",".join(str(x) for x in sorted(v)) + "]"


def main():
    global seed
    print(show(get_strongest([1, 2, 3, 4, 5], 2)))
    print(show(get_strongest([1, 1, 3, 5, 5], 2)))
    print(show(get_strongest([6, 7, 11, 7, 6, 8], 5)))
    print(show(get_strongest([6, -3, 7, 2, 11], 3)))
    print(show(get_strongest([-7, 22, 17, 3], 2)))
    print(show(get_strongest([42], 1)))
    print(show(get_strongest([-9] * 5, 3)))
    print(show(get_strongest([3, -1, 4, -1, 5, -9, 2, 6], 8)))
    seed = 1471
    most = draw(100000, 100000)
    got = get_strongest(most, 50000)
    print(f"10^5 values: {len(got)} strongest, sum {sum(got)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 60
        top = next_random() % 1001
        k = 1 + next_random() % n
        got = sorted(get_strongest(draw(n, top), k))
        for x in got:
            check = (check * 31 + x + 1000) % 1000000007
    print(f"3000 random arrays: checksum {check}")


main()
