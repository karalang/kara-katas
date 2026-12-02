# LeetCode #3067 -- the ★ arm's mirror: for each centre, a stack walk
# into each neighbour's side counts the servers at a distance that is a
# multiple of the speed, and each side's count meets the running sum of
# the sides before it.


def neighbours_of(edges):
    adj = [[] for _ in range(len(edges) + 1)]
    for a, b, w in edges:
        adj[a].append((b, w))
        adj[b].append((a, w))
    return adj


def count_pairs_of_connectable_servers(edges, signal_speed):
    adj = neighbours_of(edges)
    n = len(adj)
    answer = [0] * n
    for c in range(n):
        before = 0
        for first, weight in adj[c]:
            count = 0
            stack = [(first, c, weight)]
            while stack:
                v, parent, dist = stack.pop()
                if dist % signal_speed == 0:
                    count += 1
                for nxt, w in adj[v]:
                    if nxt != parent:
                        stack.append((nxt, v, dist + w))
            answer[c] += before * count
            before += count
    return answer


def fold(counts):
    s = 0
    check = 0
    for c in counts:
        s += c
        check = (check * 31 + c) % 1000000007
    return s, check


seed = 3067


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    ex1 = count_pairs_of_connectable_servers([[0, 1, 1], [1, 2, 5], [2, 3, 13], [3, 4, 9], [4, 5, 2]], 1)
    ex2 = count_pairs_of_connectable_servers([[0, 6, 3], [6, 5, 3], [0, 3, 1], [3, 2, 7], [3, 1, 6], [3, 4, 2]], 3)
    print(f"{show(ex1)} {show(ex2)}")
    path = [[i - 1, i, 1] for i in range(1, 1000)]
    star = [[0, i, 1] for i in range(1, 1000)]
    ps, pc = fold(count_pairs_of_connectable_servers(path, 1))
    ss, sc = fold(count_pairs_of_connectable_servers(star, 1))
    print(f"path {ps} {pc}, star {ss} {sc}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + nr() % 39
        heaviest = [3, 10, 1000000][nr() % 3]
        a = nr()
        speed = 1 + a % [2, 5, 1000000][nr() % 3]
        edges = []
        for v in range(1, n):
            u = nr() % v
            w = 1 + nr() % heaviest
            edges.append([u, v, w])
        s, c = fold(count_pairs_of_connectable_servers(edges, speed))
        total += s
        check = (check * 31 + c) % 1000000007
    print(f"2000 random trees: {total} pairs, checksum {check}")


main()
