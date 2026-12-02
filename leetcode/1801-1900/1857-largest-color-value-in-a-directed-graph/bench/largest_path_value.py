# LeetCode #1857: Largest Color Value in a Directed Graph -- the bench in
# Python: the ★ arm over 20 calls on 10 graphs of 10^5 nodes of random
# colors and up to 10^5 random edges from a lower node to a higher, built
# once, each call's graph drawn from the checksum so far. Each call is
# handed the graph itself, not a copy.
from collections import deque


def largest_path_value(colors, edges):
    n = len(colors)
    nxt = [[] for _ in range(n)]
    indegree = [0] * n
    for a, b in edges:
        nxt[a].append(b)
        indegree[b] += 1
    count = [[0] * 26 for _ in range(n)]
    queue = deque(v for v in range(n) if indegree[v] == 0)
    seen = 0
    best = 0
    while queue:
        v = queue.popleft()
        seen += 1
        c = ord(colors[v]) - 97
        count[v][c] += 1
        best = max(best, count[v][c])
        for w in nxt[v]:
            for k in range(26):
                count[w][k] = max(count[w][k], count[v][k])
            indegree[w] -= 1
            if indegree[w] == 0:
                queue.append(w)
    return -1 if seen < n else best


seed = 1857


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def main():
    n = 100000
    colors = []
    graphs = []
    for _ in range(10):
        colors.append("".join(chr(97 + next_random() % 26) for _ in range(n)))
        edges = []
        for _ in range(n):
            a = wide_random() % n
            b = wide_random() % n
            if a < b:
                edges.append([a, b])
            elif b < a:
                edges.append([b, a])
        graphs.append(edges)
    check = 0
    for call in range(20):
        g = (check * 7 + call) % 10
        check = (check * 31 + largest_path_value(colors[g], graphs[g])) % 1000000007
    print(f"20 calls: checksum {check}")


main()
