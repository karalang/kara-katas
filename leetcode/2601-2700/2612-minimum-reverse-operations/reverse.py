"""LeetCode #2612: Minimum Reverse Operations -- the Python mirror of the
★ arm: a breadth-first search over the places not yet reached, kept in
two sorted lists by parity, each step taking the range it can reach."""

from bisect import bisect_left, bisect_right
from collections import deque


def min_reverse_operations(n, p, banned, k):
    steps = [-1] * n
    is_banned = [False] * n
    for b in banned:
        is_banned[b] = True
    open_ = [[], []]
    for i in range(n):
        if i != p and not is_banned[i]:
            open_[i % 2].append(i)
    steps[p] = 0
    queue = deque([p])
    while queue:
        pos = queue.popleft()
        first = max(pos - k + 1, 0)
        last = min(pos, n - k)
        low = 2 * first + k - 1 - pos
        high = 2 * last + k - 1 - pos
        if low > high:
            continue
        s = open_[low % 2]
        a = bisect_left(s, low)
        b = bisect_right(s, high)
        reached = s[a:b]
        del s[a:b]
        for j in reached:
            steps[j] = steps[pos] + 1
            queue.append(j)
    return steps


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        (4, 0, [1, 2], 4),
        (5, 0, [2, 4], 3),
        (4, 2, [0, 1, 3], 1),
        (1, 0, [], 1),
        (3, 1, [], 1),
        (5, 0, [], 2),
    ]
    for n, p, banned, k in fixed:
        print(f"n {n}, p {p}, banned {show(banned)}, k {k} -> {show(min_reverse_operations(n, p, banned, k))}")
    seed = [2612]
    for count, most in [(2000, 12), (3, 2000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % most + 1
            p = next_random(seed) % n
            k = next_random(seed) % n + 1
            banned = [i for i in range(n) if next_random(seed) % 4 == 0 and i != p]
            for steps in min_reverse_operations(n, p, banned, k):
                total += steps
                check = (check * 31 + steps + 1) % 1000000007
        print(f"{count} arrays of up to {most} places: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
