# LeetCode #1916: Count Ways to Build Rooms in an Ant Colony --
# the bench in Python: the ★ arm over 200 calls, as ways_to_build_rooms.kara.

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
    seed = [1916]
    trees = [tree_of(seed, 100000) for _ in range(20)]
    check = 0
    for i in range(200):
        ways = ways_to_build_rooms(trees[(check + i) % 20])
        check = (check * 31 + ways) % 1000000007
    print(f"200 calls: checksum {check}")


main()
