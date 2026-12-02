# LeetCode #1921: Eliminate Maximum Number of Monsters -- bench: the ★ arm
# over 20 games of 10^5 monsters built once, 200 calls


def eliminate_maximum(dist, speed):
    arrival = sorted((d + s - 1) // s for d, s in zip(dist, speed))
    for i, a in enumerate(arrival):
        if a <= i:
            return i
    return len(arrival)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def game(seed, n):
    speed = []
    dist = []
    for i in range(n):
        s = 1 + next_random(seed) % 10
        speed.append(s)
        dist.append((i + 1) * s + next_random(seed) % s)
    for i in range(n - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        speed[i], speed[j] = speed[j], speed[i]
        dist[i], dist[j] = dist[j], dist[i]
    early = next_random(seed) % n
    dist[early] = 1 + next_random(seed) % dist[early]
    return dist, speed


def main():
    seed = [1921]
    games = [game(seed, 100000) for _ in range(20)]
    check = 0
    for i in range(200):
        d, s = games[(check + i) % 20]
        check = (check * 31 + eliminate_maximum(d, s)) % 1000000007
    print(f"200 calls: checksum {check}")


main()
