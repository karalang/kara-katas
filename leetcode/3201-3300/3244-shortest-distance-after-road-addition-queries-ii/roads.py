# LeetCode #3244 -- no two new roads cross, so a road u -> v whose
# start is still on the shortest route takes every city strictly
# between u and v off it for good, and the distance is the number of
# cities left on it, less one. Each city keeps the next city on the
# route; a road walks that chain from u to v, marking each city it
# passes as gone. Every city goes at most once. O(n + q)


def shortest_distance_after_queries(n, queries):
    nxt = list(range(1, n + 1))
    left = n
    answer = []
    for u, v in queries:
        if nxt[u] >= 0 and nxt[u] < v:
            i = nxt[u]
            while i < v:
                after = nxt[i]
                nxt[i] = -1
                left -= 1
                i = after
            nxt[u] = v
        answer.append(left - 1)
    return answer


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def crosses(a, b):
    return (a[0] < b[0] < a[1] < b[1]) or (b[0] < a[0] < b[1] < a[1])


def random_queries(n, count, seed):
    queries = []
    for _ in range(20 * count):
        if len(queries) == count:
            break
        u = next_random(seed) % (n - 2)
        v = u + 2 + next_random(seed) % (n - u - 2)
        road = [u, v]
        if all(q != road and not crosses(q, road) for q in queries):
            queries.append(road)
    return queries


def levels(n, seed):
    queries = []
    step = 2
    while step < n:
        start = 0
        while start + step < n:
            queries.append([start, start + step])
            start += step
        step *= 2
    for i in range(len(queries) - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        queries[i], queries[j] = queries[j], queries[i]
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
        (8, [[0, 7], [2, 5], [0, 3]]),
        (8, [[1, 6], [3, 5], [0, 7]]),
    ]
    for n, queries in cases:
        print(show(shortest_distance_after_queries(n, queries)))
    seed = [3244]
    nested = levels(100000, seed)
    pairs = [[2 * i, 2 * i + 2] for i in range(49999)]
    late = [[0, 99999]] + [[2 * i, 2 * i + 2] for i in range(49999)]
    a = fold(shortest_distance_after_queries(100000, nested))
    b = fold(shortest_distance_after_queries(100000, pairs))
    c = fold(shortest_distance_after_queries(100000, late))
    print(f"{len(nested)} ({a[0]}, {a[1]}) ({b[0]}, {b[1]}) ({c[0]}, {c[1]})")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random(seed) % 38
        count = 1 + next_random(seed) % 30
        queries = random_queries(n, count, seed)
        last, folded = fold(shortest_distance_after_queries(n, queries))
        total += last
        check = (check * 31 + folded) % 1000000007
    print(f"3000 random cases: last-distance sum {total}, checksum {check}")


main()
