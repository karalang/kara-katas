# LeetCode #2924: Find Champion II -- the bench's Python mirror (see
# champion.kara).


def find_champion(n, edges):
    indegree = [0] * n
    for _, b in edges:
        indegree[b] += 1
    champion = -1
    for team in range(n):
        if indegree[team] == 0:
            if champion >= 0:
                return -1
            champion = team
    return champion


def main():
    seed = 2924

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 2000, 100, 100
    odds = [1, 3, 20, 200]
    cases = []
    for c in range(count):
        order = list(range(n))
        for i in range(n - 1, 0, -1):
            j = next_random() % (i + 1)
            order[i], order[j] = order[j], order[i]
        edges = []
        for a in range(n):
            for b in range(a + 1, n):
                if next_random() % odds[c % 4] == 0:
                    edges.append([order[a], order[b]])
        cases.append(edges)
    check = 0
    for rnd in range(rounds):
        for edges in cases:
            check = (check * 31 + find_champion(n, edges) + 1 + rnd) % 1000000007
    print(f"{count} DAGs of {n}, {rounds} rounds: checksum {check}")


main()
