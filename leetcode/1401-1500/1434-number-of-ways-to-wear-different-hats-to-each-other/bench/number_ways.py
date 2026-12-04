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


def main():
    seed = 1434
    check = 0
    for _ in range(1000):
        hats = []
        for _ in range(10):
            seed = (seed * 1103515245 + 12345) % 2147483648
            want = 10 + seed // 65536 % 31
            liked = []
            taken = [False] * 41
            while len(liked) < want:
                seed = (seed * 1103515245 + 12345) % 2147483648
                h = 1 + seed // 65536 % 40
                if not taken[h]:
                    taken[h] = True
                    liked.append(h)
            hats.append(liked)
        check = (check * 131 + number_ways(hats)) % 1000000007
    print(f"1000 cases of 10 people: checksum {check}")


main()
