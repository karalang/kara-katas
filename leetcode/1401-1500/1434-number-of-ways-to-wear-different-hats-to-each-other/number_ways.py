# LeetCode #1434: Number of Ways to Wear Different Hats to Each Other -- the
# Python mirror of number_ways.kara: the hats in turn over the sets of
# people already wearing one, the sets taken from the largest down


def number_ways(hats):
    modulus = 1000000007
    n = len(hats)
    likers = [[] for _ in range(41)]
    for p, liked in enumerate(hats):
        for h in liked:
            likers[h].append(p)
    ways = [0] * (1 << n)
    ways[0] = 1
    for h in range(1, 41):
        for mask in range((1 << n) - 1, -1, -1):
            if ways[mask] == 0:
                continue
            for p in likers[h]:
                if mask & (1 << p) == 0:
                    nxt = mask | (1 << p)
                    ways[nxt] = (ways[nxt] + ways[mask]) % modulus
    return ways[(1 << n) - 1]


# ---- test harness ---------------------------------------------------------

seed = 1434


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def drawn(n, most, top):
    hats = []
    for _ in range(n):
        want = 1 + next_random() % min(most, top)
        liked = []
        while len(liked) < want:
            h = 1 + next_random() % top
            if h not in liked:
                liked.append(h)
        hats.append(liked)
    return hats


def main():
    cases = [
        [[3, 4], [4, 5], [5]],
        [[3, 5, 1], [3, 5]],
        [[1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4]],
        [[1, 2, 3], [2, 3, 5, 6], [1, 3, 7, 9], [1, 8, 9], [2, 5, 7]],
        [[1]],
        [[1], [1]],
        [[40], [39, 40]],
        [[1, 2], [1, 2], [1, 2]],
    ]
    print(" ".join(str(number_ways(h)) for h in cases))
    all_hats = list(range(1, 41))
    ten = list(range(1, 11))
    drawn_most = drawn(10, 40, 40)
    print(f"10 people: {number_ways([all_hats] * 10)} {number_ways([ten] * 10)} {number_ways(drawn_most)}")
    check = 0
    total = 0
    for _ in range(2000):
        n = 1 + next_random() % 10
        most = 1 + next_random() % 40
        top = 1 + next_random() % 40
        got = number_ways(drawn(n, most, top))
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


main()
