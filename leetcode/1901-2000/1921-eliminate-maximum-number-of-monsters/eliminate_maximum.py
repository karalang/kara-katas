# LeetCode #1921: Eliminate Maximum Number of Monsters --
# the ★ arm in Python


def eliminate_maximum(dist, speed):
    arrival = sorted((d + s - 1) // s for d, s in zip(dist, speed))
    for i, a in enumerate(arrival):
        if a <= i:
            return i
    return len(arrival)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    print(f"{eliminate_maximum([1, 3, 4], [1, 1, 1])} {eliminate_maximum([1, 1, 2, 3], [1, 1, 1, 1])} {eliminate_maximum([3, 2, 4], [5, 3, 2])}")
    cases = [([1], [1]), ([1, 1], [1, 1]), ([2, 4], [2, 2]), ([5, 5, 5], [2, 2, 2]), ([4, 4, 4], [2, 2, 2]), ([100000, 100000, 1], [1, 1, 100000])]
    print(" ".join(str(eliminate_maximum(d, s)) for d, s in cases))
    seed = [1921]
    n = 100000
    speed = [1 + next_random(seed) % 10 for _ in range(n)]
    dist = [(i + 1) * speed[i] + next_random(seed) % speed[i] for i in range(n)]
    early = next_random(seed) % n
    dist[early] = 1 + next_random(seed) % dist[early]
    paced = [(i + 1) * 3 for i in range(n)]
    print(f"the most: {eliminate_maximum(dist, speed)} {eliminate_maximum(paced, [3] * n)} {eliminate_maximum([100000] * n, [100] * n)}")
    everyone = 0
    check = 0
    for _ in range(3000):
        k = 1 + next_random(seed) % 10
        d = [1 + next_random(seed) % 8 for _ in range(k)]
        s = [1 + next_random(seed) % 4 for _ in range(k)]
        got = eliminate_maximum(d, s)
        if got == k:
            everyone += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {everyone} with every monster shot, checksum {check}")


main()
