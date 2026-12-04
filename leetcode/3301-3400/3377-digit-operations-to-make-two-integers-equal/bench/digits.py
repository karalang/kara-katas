# LeetCode #3377 -- the bench in Python, the ★ arm: every number of n's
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


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # four digits, the constraints' most: 600 rounds, the r-th walking
    # between two numbers from 1000 to 9999 drawn for it
    seed = [3377]
    total = 0
    check = 0
    for _ in range(600):
        n = 1000 + next_random(seed) % 9000
        m = 1000 + next_random(seed) % 9000
        got = min_operations(n, m)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"600 rounds over four digits: sum {total}, checksum {check}")


main()
