# LeetCode #1938: Maximum Genetic Difference Query -- the bench in Python

BITS = 18


def max_genetic_difference(parents, queries):
    # the queries gathered at their nodes, and the tree walked once from the
    # root with an explicit stack, a binary trie of the values on the path
    # down counting the values under each trie node
    n = len(parents)
    children = [[] for _ in range(n)]
    root = 0
    for i in range(n):
        if parents[i] == -1:
            root = i
        else:
            children[parents[i]].append(i)
    at = [[] for _ in range(n)]
    for q in range(len(queries)):
        at[queries[q][0]].append(q)
    answers = [0] * len(queries)
    nxt = [0, 0]
    count = [0]
    stack = [(root, True)]
    while stack:
        node, entering = stack.pop()
        delta = 1 if entering else -1
        t = 0
        count[0] += delta
        for b in range(BITS - 1, -1, -1):
            bit = (node >> b) & 1
            if nxt[2 * t + bit] == 0:
                nxt[2 * t + bit] = len(count)
                count.append(0)
                nxt.append(0)
                nxt.append(0)
            t = nxt[2 * t + bit]
            count[t] += delta
        if not entering:
            continue
        for q in at[node]:
            val = queries[q][1]
            t = 0
            best = 0
            for b in range(BITS - 1, -1, -1):
                want = 1 - ((val >> b) & 1)
                other = nxt[2 * t + want]
                if other != 0 and count[other] > 0:
                    best |= 1 << b
                    t = other
                else:
                    t = nxt[2 * t + 1 - want]
            answers[q] = best
        stack.append((node, False))
        for c in children[node]:
            stack.append((c, True))
    return answers


seed = 1938


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def two():
    a = next_random()
    b = next_random()
    return a * 32768 + b


n = 100000
label = list(range(n))
for i in range(n - 1, 0, -1):
    j = two() % (i + 1)
    label[i], label[j] = label[j], label[i]
parents = [-1] * n
for i in range(1, n):
    parents[label[i]] = label[two() % i]
sets = []
for _ in range(10):
    queries = []
    for _ in range(30000):
        node = two() % n
        queries.append([node, two() % 200001])
    sets.append(queries)
check = 0
for _ in range(20):
    for a in max_genetic_difference(parents, sets[check % 10]):
        check = (check * 31 + a + 1) % 1000000007
print(f"20 calls: checksum {check}")
