# LeetCode #3067 -- the bench twin of servers.kara.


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


seed = 3067


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 20, 1000, 2
    trees = []
    for _ in range(count):
        edges = []
        for v in range(1, size):
            u = nr() % v
            w = 1 + nr() % 1000
            edges.append([u, v, w])
        trees.append(edges)
    check = 0
    for rnd in range(rounds):
        for edges in trees:
            for x in count_pairs_of_connectable_servers(edges, 2 + rnd):
                check = (check * 31 + x) % 1000000007
    print(f"{count} trees of {size} servers, {rounds} rounds: checksum {check}")


main()
