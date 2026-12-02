# LeetCode #1857: Largest Color Value in a Directed Graph -- the ★ arm in Python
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


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def pairs(flat):
    return [flat[i:i + 2] for i in range(0, len(flat), 2)]


def main():
    global seed
    print(f"{largest_path_value('abaca', pairs([0, 1, 0, 2, 2, 3, 3, 4]))} {largest_path_value('a', pairs([0, 0]))}")
    print(f"{largest_path_value('z', [])} {largest_path_value('abcab', [])} {largest_path_value('aaaa', pairs([0, 1, 1, 2, 2, 3]))} {largest_path_value('abba', pairs([0, 1, 0, 2, 1, 3, 2, 3]))} {largest_path_value('aaab', pairs([0, 1, 1, 2, 3, 3]))} {largest_path_value('bab', pairs([0, 1, 0, 1, 1, 2]))}")
    n = 100000
    chain = [[v, v + 1] for v in range(n - 1)]
    seed = 1857
    mixed = "".join(chr(97 + next_random() % 26) for _ in range(n))
    forward = []
    for _ in range(n):
        a = wide_random() % n
        b = wide_random() % n
        if a < b:
            forward.append([a, b])
        elif b < a:
            forward.append([b, a])
    ring = chain + [[n - 1, 0]]
    same = "q" * n
    print(f"the most: {largest_path_value(same, chain)} {largest_path_value(mixed, forward)} {largest_path_value(same, ring)}")
    check = 0
    for case in range(3000):
        n = 1 + next_random() % 8
        colors = "".join(chr(97 + next_random() % 4) for _ in range(n))
        m = next_random() % 11
        edges = []
        for _ in range(m):
            a = next_random() % n
            b = next_random() % n
            if case % 2 == 1:
                edges.append([a, b])
            elif a < b:
                edges.append([a, b])
            elif b < a:
                edges.append([b, a])
        check = (check * 31 + largest_path_value(colors, edges) + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
