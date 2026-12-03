# LeetCode #3244 benchmark -- the next-pointer chain, as in roads.kara.

seed = 3244


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def shortest_distance_after_queries(n, queries):
    nxt = list(range(1, n + 1))
    left = n
    answer = []
    for q in queries:
        u, v = q[0], q[1]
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


def split_roads(n):
    # the span 0 .. n - 1 cut at a random city, and each part cut again
    # until it is shorter than 2; each part of length 2 or more is a
    # road on a coin flip, so no two cross; then shuffled
    queries = []
    stack = [(0, n - 1)]
    while stack:
        lo, hi = stack.pop()
        if hi - lo >= 2:
            if next_random() % 2 == 0:
                queries.append([lo, hi])
            mid = lo + 1 + next_random() % (hi - lo - 1)
            stack.append((lo, mid))
            stack.append((mid, hi))
    for i in range(len(queries) - 1, 0, -1):
        j = next_random() % (i + 1)
        queries[i], queries[j] = queries[j], queries[i]
    return queries


def fold(answer):
    check = 0
    for d in answer:
        check = (check * 31 + d) % 1000000007
    return answer[-1], check


def main():
    # 60 cases of 50000 cities, the roads of a random nested split, all
    # drawn before any is answered
    cases = [split_roads(50000) for _ in range(60)]
    total = 0
    check = 0
    roads = 0
    for queries in cases:
        roads += len(queries)
        last, folded = fold(shortest_distance_after_queries(50000, queries))
        total += last
        check = (check * 31 + folded) % 1000000007
    print(f"60 cases of 50000 cities, {roads} roads: last-distance sum {total}, checksum {check}")


main()
