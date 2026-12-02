# LeetCode #3123 -- the ★ arm's mirror: Dijkstra from node 0 and from node
# n - 1 with a heap of (distance, node); an edge lies on a shortest path
# when the distance to one end, its weight and the distance from the
# other end add up to the shortest.

import heapq

NONE = 2**63 - 1


def distances(n, around, start):
    dist = [NONE] * n
    dist[start] = 0
    queue = [(0, start)]
    while queue:
        d, u = heapq.heappop(queue)
        if d > dist[u]:
            continue
        for v, w in around[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(queue, (d + w, v))
    return dist


def find_answer(n, edges):
    around = [[] for _ in range(n)]
    for a, b, w in edges:
        around[a].append((b, w))
        around[b].append((a, w))
    start = distances(n, around, 0)
    end = distances(n, around, n - 1)
    shortest = start[n - 1]

    def through(x, y, w):
        return start[x] != NONE and end[y] != NONE and start[x] + w + end[y] == shortest

    return [shortest != NONE and (through(a, b, w) or through(b, a, w)) for a, b, w in edges]


seed = 3123


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def graph(n, m, heaviest):
    edges = []
    while len(edges) < m:
        a = next_random() % n
        b = next_random() % n
        if a != b:
            edges.append([a, b, 1 + next_random() % heaviest])
    return edges


def marks(answer):
    return "".join('T' if on else 'F' for on in answer)


def main():
    first = [[0, 1, 4], [0, 2, 1], [1, 3, 2], [1, 4, 3], [1, 5, 1], [2, 3, 1], [3, 5, 3], [4, 5, 2]]
    second = [[2, 0, 1], [0, 1, 1], [0, 3, 4], [3, 2, 2]]
    print(f"{marks(find_answer(6, first))} {marks(find_answer(4, second))}")
    wide = graph(3000, 15000, 2)
    on = find_answer(3000, wide)
    wide_check = 0
    for i, x in enumerate(on):
        if x:
            wide_check = (wide_check * 31 + i + 1) % 1000000007
    print(f"{sum(on)} edges on a shortest path, checksum {wide_check}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 7
        m = 1 + next_random() % 12
        g = graph(n, m, 4)
        answer = find_answer(n, g)
        for i, x in enumerate(answer):
            if x:
                total += 1
                check = (check * 31 + i + 1) % 1000000007
        check = (check * 31 + 99) % 1000000007
    print(f"3000 random graphs: edge sum {total}, checksum {check}")


main()
