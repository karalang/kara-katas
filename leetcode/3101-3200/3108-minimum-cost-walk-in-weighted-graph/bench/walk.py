# LeetCode #3108 bench -- the ★ arm's mirror: union-find with path
# halving joins the components and keeps each root's AND of its edges;
# nodes apart answer -1.


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def minimum_cost(n, edges, query):
    parent = list(range(n))
    cost = [-1] * n
    for e in edges:
        a = find(parent, e[0])
        b = find(parent, e[1])
        joined = cost[a] & cost[b] & e[2]
        parent[a] = b
        cost[b] = joined
    answers = []
    for q in query:
        if q[0] == q[1]:
            answers.append(0)
            continue
        a = find(parent, q[0])
        b = find(parent, q[1])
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


def main():
    count, n, m, q = 10, 100000, 60000, 200000
    cases = []
    for _ in range(count):
        # each weight all 30 low bits but one
        edges = [other_pair(n) + [1073741823 - (1 << (next_random() % 30))] for _ in range(m)]
        query = [other_pair(n) for _ in range(q)]
        cases.append((edges, query))
    check = 0
    for edges, query in cases:
        for a in minimum_cost(n, edges, query):
            check = (check * 31 + a + 1) % 1000000007
    print(f"{count} graphs of {n} nodes, {m} edges, {q} queries: checksum {check}")


main()
