# LeetCode #3108 -- the ★ arm's mirror: union-find with path halving,
# each root keeping the AND of every edge in its component.


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def minimum_cost(n, edges, query):
    parent = list(range(n))
    cost = [-1] * n
    for u, v, w in edges:
        a = find(parent, u)
        b = find(parent, v)
        joined = cost[a] & cost[b] & w
        parent[a] = b
        cost[b] = joined
    answers = []
    for s, t in query:
        if s == t:
            answers.append(0)
            continue
        a = find(parent, s)
        b = find(parent, t)
        answers.append(cost[a] if a == b else -1)
    return answers


seed = 3108


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def other_pair(n):
    s = next_random() % n
    t = (s + 1 + next_random() % (n - 1)) % n
    return [s, t]


def fold(answers):
    check = 0
    for a in answers:
        check = (check * 31 + a + 1) % 1000000007
    return sum(answers), check


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    first = minimum_cost(5, [[0, 1, 7], [1, 3, 7], [1, 2, 1]], [[0, 3], [3, 4]])
    second = minimum_cost(3, [[0, 2, 7], [0, 1, 15], [1, 2, 6], [1, 2, 1]], [[1, 2]])
    print(f"{show(first)} {show(second)}")
    n = 20000
    edges = []
    for _ in range(15000):
        u = next_random() % n
        v = next_random() % n
        high = next_random()
        low = next_random()
        edges.append([u, v, (high * 32 + low % 32) % 1048576])
    queries = []
    for _ in range(20000):
        queries.append(other_pair(n))
    wide_sum, wide_check = fold(minimum_cost(n, edges, queries))
    print(f"{n} nodes: answer sum {wide_sum}, checksum {wide_check}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 2 + next_random() % 11
        m = next_random() % 16
        edges = []
        for _ in range(m):
            u = next_random() % n
            v = next_random() % n
            w = next_random() % 64
            edges.append([u, v, w])
        queries = []
        for _ in range(5):
            queries.append(other_pair(n))
        s, c = fold(minimum_cost(n, edges, queries))
        total += s
        check = (check * 31 + c) % 1000000007
    print(f"5000 random graphs: answer sum {total}, checksum {check}")


main()
