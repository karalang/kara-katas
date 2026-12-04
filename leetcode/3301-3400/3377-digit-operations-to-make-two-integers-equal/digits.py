# LeetCode #3377 -- the Python mirror of the ★ arm: every number of n's
# width is a node, joined to the numbers one digit step away; entering a
# node costs its value, and primes are walls. The cheapest walk from n to m
# by Dijkstra over a heap, the primes from a sieve.
import heapq


def sieve(limit):
    prime = [True] * limit
    prime[0] = False
    prime[1] = False
    p = 2
    while p * p < limit:
        if prime[p]:
            q = p * p
            while q < limit:
                prime[q] = False
                q += p
        p += 1
    return prime


def min_operations(n, m):
    limit = 10
    while limit <= n:
        limit *= 10
    prime = sieve(limit)
    if prime[n] or prime[m]:
        return -1
    cost = [None] * limit
    cost[n] = n
    queue = [(n, n)]
    while queue:
        c, u = heapq.heappop(queue)
        if u == m:
            return c
        if c > cost[u]:
            continue
        place = 1
        while place < limit:
            digit = u // place % 10
            for step in (-1, 1):
                if (step < 0 and digit == 0) or (step > 0 and digit == 9):
                    continue
                v = u + step * place
                if not prime[v] and (cost[v] is None or c + v < cost[v]):
                    cost[v] = c + v
                    heapq.heappush(queue, (c + v, v))
            place *= 10
    return -1


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [(10, 12), (4, 8), (6, 2), (8, 8), (9, 4), (20, 91)]
    print(show([min_operations(n, m) for n, m in examples]))
    print(show([min_operations(1000, 9999), min_operations(9999, 1000), min_operations(4444, 8888)]))
    seed = [3377]
    total = 0
    check = 0
    for _ in range(2000):
        width = 1 + next_random(seed) % 3
        low = 1 if width == 1 else 10 if width == 2 else 100
        n = low + next_random(seed) % (9 * low)
        m = low + next_random(seed) % (9 * low)
        got = min_operations(n, m)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random pairs: sum {total}, checksum {check}")


main()
