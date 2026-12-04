# LeetCode #3310 -- Python mirror of methods.kara: breadth-first from k
# over the invocations marks the suspicious methods; a call into them
# from outside keeps everything, otherwise the rest remain.
from collections import deque


def remaining_methods(n, k, invocations):
    calls = [[] for _ in range(n)]
    for a, b in invocations:
        calls[a].append(b)
    suspicious = [False] * n
    suspicious[k] = True
    queue = deque([k])
    while queue:
        m = queue.popleft()
        for nxt in calls[m]:
            if not suspicious[nxt]:
                suspicious[nxt] = True
                queue.append(nxt)
    for a, b in invocations:
        if not suspicious[a] and suspicious[b]:
            return list(range(n))
    return [m for m in range(n) if not suspicious[m]]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def project(n, edges, seed):
    invocations = []
    seen = set()
    while len(invocations) < edges:
        a = next_random(seed) % n
        b = next_random(seed) % n
        if a != b and a * n + b not in seen:
            seen.add(a * n + b)
            invocations.append([a, b])
    return invocations


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        (4, 1, [[1, 2], [0, 1], [3, 2]]),
        (5, 0, [[1, 2], [0, 2], [0, 1], [3, 4]]),
        (3, 2, [[1, 2], [0, 1], [2, 0]]),
        (1, 0, []),
    ]
    for n, k, inv in examples:
        print(show(sorted(remaining_methods(n, k, inv))))
    n = 100000
    chain = [[i, i + 1] for i in range(n - 1)]
    cut = [[i, i + 1] for i in range(n - 1) if i != 69999]
    seed = [3310]
    sparse = project(n, 100000, seed)
    lines = []
    for k, inv in [(0, chain), (70000, cut), (1, sparse)]:
        left = remaining_methods(n, k, inv)
        lines.append(f"{len(left)} left, sum {sum(left)}")
    print("; ".join(lines))
    count = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 12
        edges = next_random(seed) % min(16, n * (n - 1) + 1)
        inv = project(n, edges, seed)
        k = next_random(seed) % n
        left = sorted(remaining_methods(n, k, inv))
        count += len(left)
        for m in left:
            check = (check * 31 + m + 1) % 1000000007
        check = (check * 31 + len(left)) % 1000000007
    print(f"2000 random projects: {count} methods left, checksum {check}")


main()
