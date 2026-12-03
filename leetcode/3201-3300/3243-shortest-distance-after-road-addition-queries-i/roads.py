# LeetCode #3243 -- after each new road, a breadth-first search from
# city 0 over the roads so far, every road one unit long, gives the
# distance to city n - 1. O(q (n + q))


def shortest_distance_after_queries(n, queries):
    roads = [[i + 1] if i + 1 < n else [] for i in range(n)]
    answer = []
    for u0, v0 in queries:
        roads[u0].append(v0)
        dist = [-1] * n
        dist[0] = 0
        queue = [0]
        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            for v in roads[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    queue.append(v)
        answer.append(dist[n - 1])
    return answer


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_queries(n, count, span, seed):
    seen = set()
    queries = []
    tries = 0
    while len(queries) < count and tries < 50 * count:
        tries += 1
        u = next_random(seed) % (n - 2)
        v = u + 2 + next_random(seed) % span
        if v < n and (u, v) not in seen:
            seen.add((u, v))
            queries.append([u, v])
    return queries


def fold(answer):
    check = 0
    for d in answer:
        check = (check * 31 + d) % 1000000007
    return (answer[-1], check)


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    cases = [
        (5, [[2, 4], [0, 2], [0, 4]]),
        (4, [[0, 3], [0, 2]]),
        (3, [[0, 2]]),
        (8, [[1, 3], [3, 5], [5, 7], [0, 2]]),
    ]
    for n, queries in cases:
        print(show(shortest_distance_after_queries(n, queries)))
    seed = [3243]
    short = random_queries(500, 500, 3, seed)
    long = random_queries(500, 500, 498, seed)
    chained = [[3 * k, 3 * k + 3] for k in range(166)]
    a = fold(shortest_distance_after_queries(500, short))
    b = fold(shortest_distance_after_queries(500, long))
    c = fold(shortest_distance_after_queries(500, chained))
    print(f"({a[0]}, {a[1]}) ({b[0]}, {b[1]}) ({c[0]}, {c[1]})")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random(seed) % 38
        count = 1 + next_random(seed) % 40
        span = 1 + next_random(seed) % 9
        queries = random_queries(n, count, span, seed)
        last, folded = fold(shortest_distance_after_queries(n, queries))
        total += last
        check = (check * 31 + folded) % 1000000007
    print(f"3000 random cases: last-distance sum {total}, checksum {check}")


main()
