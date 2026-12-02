# LeetCode #1916: Count Ways to Build Rooms in an Ant Colony --
# the ★ arm in Python

MOD = 1000000007


def ways_to_build_rooms(prev_room):
    n = len(prev_room)
    size = [1] * n
    children = [[] for _ in range(n)]
    for v in range(1, n):
        children[prev_room[v]].append(v)
    order = [0]
    at = 0
    while at < len(order):
        v = order[at]
        at += 1
        order.extend(children[v])
    for v in reversed(order):
        if v != 0:
            size[prev_room[v]] += size[v]
    product = 1
    factorial = 1
    for v in range(n):
        product = product * size[v] % MOD
        factorial = factorial * (v + 1) % MOD
    return factorial * pow(product, MOD - 2, MOD) % MOD


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def tree_of(seed, n):
    order = list(range(n))
    for i in range(n - 1, 1, -1):
        j = 1 + next_random(seed) % i
        order[i], order[j] = order[j], order[i]
    prev = [-1] * n
    for i in range(1, n):
        prev[order[i]] = order[next_random(seed) % i]
    return prev


def main():
    print(f"{ways_to_build_rooms([-1, 0, 1])} {ways_to_build_rooms([-1, 0, 0, 1, 2])}")
    edges = [[-1], [-1, 0, 0, 0, 0], [-1, 0, 1, 2, 3], [-1, 2, 3, 4, 0], [-1, 0, 0, 1, 2, 3, 4], [-1, 0, 0, 1, 1, 2, 2]]
    print(" ".join(str(ways_to_build_rooms(e)) for e in edges))
    seed = [1916]
    n = 100000
    wild = tree_of(seed, n)
    chain = [-1 if v == 0 else 0 if v == n - 1 else v + 1 for v in range(n)]
    star = [-1 if v == 0 else 0 for v in range(n)]
    heap = [-1 if v == 0 else (v - 1) // 2 for v in range(n)]
    print(f"the most: {ways_to_build_rooms(wild)} {ways_to_build_rooms(chain)} {ways_to_build_rooms(star)} {ways_to_build_rooms(heap)}")
    one = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 10
        prev = tree_of(seed, n)
        ways = ways_to_build_rooms(prev)
        if ways == 1:
            one += 1
        check = (check * 31 + ways) % 1000000007
    print(f"3000 random cases: {one} with one order, checksum {check}")


main()
