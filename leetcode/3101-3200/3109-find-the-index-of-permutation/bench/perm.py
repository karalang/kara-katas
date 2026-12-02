# LeetCode #3109 bench -- the ★ arm's mirror: place by place, the unused
# values smaller than perm[i], counted with a Fenwick tree over the
# values, each weighted by (n - 1 - i)!.

MOD = 1000000007


def get_permutation_index(perm):
    n = len(perm)
    factorial = [1] * (n + 1)
    for i in range(1, n + 1):
        factorial[i] = factorial[i - 1] * i % MOD
    tree = [0] * (n + 1)
    index = 0
    for i, value in enumerate(perm):
        used = 0
        at = value - 1
        while at > 0:
            used += tree[at]
            at -= at & -at
        smaller = value - 1 - used
        index = (index + smaller * factorial[n - 1 - i]) % MOD
        at = value
        while at <= n:
            tree[at] += 1
            at += at & -at
    return index


seed = 3109


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def shuffled(n):
    perm = list(range(1, n + 1))
    i = n - 1
    while i > 0:
        j = (next_random() * 32768 + next_random()) % (i + 1)
        perm[i], perm[j] = perm[j], perm[i]
        i -= 1
    return perm


def main():
    count, n = 8, 200000
    cases = [shuffled(n) for _ in range(count)]
    check = 0
    for perm in cases:
        check = (check * 31 + get_permutation_index(perm)) % 1000000007
    print(f"{count} permutations of {n} values: checksum {check}")


main()
