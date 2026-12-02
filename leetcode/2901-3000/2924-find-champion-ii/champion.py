# LeetCode #2924: Find Champion II -- the Python mirror of the ★ arm
# (champion.kara): the only team of in-degree 0.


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

    def random_dag(n, odds):
        order = list(range(n))
        for i in range(n - 1, 0, -1):
            j = next_random() % (i + 1)
            order[i], order[j] = order[j], order[i]
        edges = []
        for a in range(n):
            for b in range(a + 1, n):
                if next_random() % odds == 0:
                    edges.append([order[a], order[b]])
        for i in range(len(edges) - 1, 0, -1):
            j = next_random() % (i + 1)
            edges[i], edges[j] = edges[j], edges[i]
        return edges

    print(f"{find_champion(3, [[0, 1], [1, 2]])} {find_champion(4, [[0, 2], [1, 3], [1, 2]])} {find_champion(1, [])}")
    odds = [1, 3, 20, 200]
    none = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 100
        edges = random_dag(n, odds[next_random() % 4])
        champion = find_champion(n, edges)
        if champion < 0:
            none += 1
        check = (check * 31 + champion + 1) % 1000000007
    print(f"20000 random DAGs: {none} with no champion, checksum {check}")


main()
