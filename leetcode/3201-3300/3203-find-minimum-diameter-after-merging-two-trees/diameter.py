# LeetCode #3203 -- the two-sweeps arm in Python, mirrored line for line.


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw_tree(n, reach, seed):
    return [(i - 1 - next_random(seed) % min(i, reach), i) for i in range(1, n)]


def main():
    cases = [
        ([(0, 1), (0, 2), (0, 3)], [(0, 1)]),
        ([(0, 1), (0, 2), (0, 3), (2, 4), (2, 5), (3, 6), (2, 7)], [(0, 1), (0, 2), (0, 3), (2, 4), (2, 5), (3, 6), (2, 7)]),
        ([], []),
        ([], [(0, 1), (1, 2)]),
    ]
    print("[" + ", ".join(str(minimum_diameter_after_merge(a, b)) for a, b in cases) + "]")
    seed = [3203]
    path = [(i - 1, i) for i in range(1, 100000)]
    star = [(0, i) for i in range(1, 100000)]
    random1 = draw_tree(100000, 100000, seed)
    random2 = draw_tree(100000, 100000, seed)
    narrow1 = draw_tree(100000, 3, seed)
    narrow2 = draw_tree(100000, 3, seed)
    print(f"[{minimum_diameter_after_merge(path, star)}, {minimum_diameter_after_merge(random1, random2)}, {minimum_diameter_after_merge(narrow1, narrow2)}]")
    total = 0
    check = 0
    for t in range(1000):
        reach = 1 + next_random(seed) % 6 if t % 2 == 0 else 40
        n1 = 1 + next_random(seed) % 40
        n2 = 1 + next_random(seed) % 40
        d = minimum_diameter_after_merge(draw_tree(n1, reach, seed), draw_tree(n2, reach, seed))
        total += d
        check = (check * 31 + d) % 1000000007
    print(f"1000 random pairs: diameter sum {total}, checksum {check}")


main()
