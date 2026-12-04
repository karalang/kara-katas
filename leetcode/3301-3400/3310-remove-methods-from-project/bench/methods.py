# LeetCode #3310 -- the bench, in Python, the same as methods.kara:
# breadth-first from k over the invocations marks the suspicious
# methods; a call into them from outside keeps everything, otherwise
# the rest remain.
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


def main():
    # 6 projects of 100000 methods, the constraints' most, in
    # groups of 8 that call only forward within the group, with 100000
    # distinct invocations, each asked about 8 methods k; all
    # drawn before any is answered
    n = 100000
    seed = [3310]
    cases = []
    for _ in range(6):
        invocations = []
        seen = set()
        while len(invocations) < n:
            group = next_random(seed) % (n // 8)
            a = group * 8 + next_random(seed) % 8
            b = group * 8 + next_random(seed) % 8
            if a < b and a * n + b not in seen:
                seen.add(a * n + b)
                invocations.append([a, b])
        ks = [next_random(seed) % n for _ in range(8)]
        cases.append((invocations, ks))
    count = 0
    check = 0
    for invocations, ks in cases:
        for k in ks:
            left = remaining_methods(n, k, invocations)
            count += len(left)
            check = (check * 31 + len(left) + sum(left) % 1000000007) % 1000000007
    print(f"{len(cases)} projects of {n} methods, 8 questions each: {count} methods left, checksum {check}")


main()
