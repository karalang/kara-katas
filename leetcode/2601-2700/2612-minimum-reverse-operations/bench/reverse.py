"""LeetCode #2612: Minimum Reverse Operations -- in Python, benched with
the jump pointer arm, the same algorithm as reverse.kara, and the same
workload."""

from collections import deque


def find(nxt, i):
    root = i
    while nxt[root] != root:
        root = nxt[root]
    while nxt[i] != root:
        nxt[i], i = root, nxt[i]
    return root


def min_reverse_operations(n, p, banned, k):
    steps = [-1] * n
    nxt = list(range(n + 2))
    for b in banned + [p]:
        nxt[b] = b + 2
    steps[p] = 0
    queue = deque([p])
    while queue:
        pos = queue.popleft()
        low = 2 * max(pos - k + 1, 0) + k - 1 - pos
        high = 2 * min(pos, n - k) + k - 1 - pos
        j = find(nxt, low)
        while j <= high:
            steps[j] = steps[pos] + 1
            queue.append(j)
            nxt[j] = j + 2
            j = find(nxt, j)
    return steps


def main():
    seed = 2612

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    n = 100000
    is_banned = [next_random() % 8 == 0 for _ in range(n)]
    check = 0
    for p_ in range(40):
        for _ in range(10):
            i = wide() % n
            is_banned[i] = not is_banned[i]
        p = wide() % n
        is_banned[p] = False
        k = wide() % n + 1
        banned = [i for i in range(n) if is_banned[i]]
        total = sum(s + 1 for s in min_reverse_operations(n, p, banned, k))
        check = (check * 31 + total % 1000000007 + p_) % 1000000007
    print(f"40 passes over 100000 places: checksum {check}")


if __name__ == "__main__":
    main()
