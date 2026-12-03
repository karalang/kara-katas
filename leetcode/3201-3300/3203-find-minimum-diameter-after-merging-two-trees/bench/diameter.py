# Mirror of diameter.kara (the ★ arm) and its bench.


def farthest(adjacent, start):
    distance = [-1] * len(adjacent)
    distance[start] = 0
    queue = [start]
    head = 0
    best = (start, 0)
    while head < len(queue):
        node = queue[head]
        head += 1
        if distance[node] > best[1]:
            best = (node, distance[node])
        for nxt in adjacent[node]:
            if distance[nxt] < 0:
                distance[nxt] = distance[node] + 1
                queue.append(nxt)
    return best


def diameter(edges):
    adjacent = [[] for _ in range(len(edges) + 1)]
    for a, b in edges:
        adjacent[a].append(b)
        adjacent[b].append(a)
    end, _ = farthest(adjacent, 0)
    return farthest(adjacent, end)[1]


def minimum_diameter_after_merge(edges1, edges2):
    d1 = diameter(edges1)
    d2 = diameter(edges2)
    return max(d1, d2, (d1 + 1) // 2 + (d2 + 1) // 2 + 1)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3203]
    pairs = []
    for reach in [10, 100, 1000, 100000]:
        e1 = [(i - 1 - next_random(seed) % min(i, reach), i) for i in range(1, 100000)]
        e2 = [(i - 1 - next_random(seed) % min(i, reach), i) for i in range(1, 100000)]
        pairs.append((e1, e2))
    total = 0
    check = 0
    for _ in range(5):
        for e1, e2 in pairs:
            d = minimum_diameter_after_merge(e1, e2)
            total += d
            check = (check * 31 + d) % 1000000007
    print(f"4 pairs of trees of 100000 nodes, 5 rounds: diameter sum {total}, checksum {check}")


main()
