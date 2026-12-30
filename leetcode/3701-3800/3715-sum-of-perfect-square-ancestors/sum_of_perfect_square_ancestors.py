# LeetCode #3715: Sum of Perfect Square
# Ancestors -- the star arm mirrored in
# Python. Reduce each value to its
# squarefree kernel with a
# smallest-prime-factor sieve, then an
# iterative DFS keeps a dict of kernel
# counts on the current root path; a
# node adds the path count of its own
# kernel. The output is byte-identical
# to the Kara arms.


def sum_of_ancestors(n, edges, nums):
    if n <= 1 or not nums:
        return 0
    maxv = max(max(nums), 1)
    spf = [0] * (maxv + 1)
    if maxv >= 1:
        spf[1] = 1
    for i in range(2, maxv + 1):
        if spf[i] == 0:
            spf[i] = i
            j = i * i
            while j <= maxv:
                if spf[j] == 0:
                    spf[j] = i
                j += i
    kernels = []
    for x in nums:
        rest = x
        kernel = 1
        while rest > 1:
            p = spf[rest]
            if kernel % p == 0:
                kernel //= p
            else:
                kernel *= p
            rest //= p
        kernels.append(kernel)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    counts = {}
    stack = [(0, -1, 0)]
    ans = 0
    while stack:
        node, parent, stage = stack.pop()
        k = kernels[node]
        if stage == 1:
            counts[k] = counts.get(k, 0) - 1
        else:
            ans += counts.get(k, 0)
            counts[k] = counts.get(k, 0) + 1
            stack.append((node, parent, 1))
            for v in adj[node]:
                if v != parent:
                    stack.append((v, node, 0))
    return ans


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_case(n, rng):
    pool = [1, 2, 3, 4, 6, 8, 9, 12, 16, 18,
            25, 27, 32, 36, 49, 50, 72, 98,
            100, 192]
    edges = []
    for i in range(1, n):
        parent = rng.next() % i
        if rng.next() % 2 == 0:
            edges.append([parent, i])
        else:
            edges.append([i, parent])
    nums = [pool[rng.next() % len(pool)]
            for _ in range(n)]
    return edges, nums


def main():
    case_ns = [3, 3, 4, 1, 2, 2, 5, 5, 6, 4,
               7, 5, 3, 6]
    case_edges = [
        [[0, 1], [1, 2]],
        [[0, 1], [0, 2]],
        [[0, 1], [0, 2], [1, 3]],
        [],
        [[0, 1]],
        [[0, 1]],
        [[0, 1], [1, 2], [2, 3], [3, 4]],
        [[0, 1], [0, 2], [0, 3], [0, 4]],
        [[0, 1], [1, 2], [1, 3], [3, 4],
         [3, 5]],
        [[2, 0], [2, 1], [3, 1]],
        [[0, 1], [0, 2], [1, 3], [1, 4],
         [2, 5], [2, 6]],
        [[0, 1], [1, 2], [2, 3], [3, 4]],
        [[0, 1], [0, 2]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5]],
    ]
    case_nums = [
        [2, 8, 2],
        [1, 2, 4],
        [1, 2, 9, 4],
        [100000],
        [1, 1],
        [2, 3],
        [1, 1, 1, 1, 1],
        [4, 9, 16, 2, 3],
        [6, 24, 6, 54, 6, 150],
        [8, 2, 18, 32],
        [2, 3, 5, 12, 27, 20, 45],
        [99991, 99991, 1, 100000, 100000],
        [100000, 10, 1000],
        [12, 3, 27, 75, 48, 192],
    ]
    print(" ".join(
        str(sum_of_ancestors(case_ns[i],
                             case_edges[i],
                             case_nums[i]))
        for i in range(len(case_ns))))
    rng = Lcg(3715)
    big = 0
    for _ in range(100):
        edges, nums = gen_case(80, rng)
        big = fold(big, sum_of_ancestors(
            80, edges, nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3715)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 16
        edges, nums = gen_case(n, rng)
        check = fold(check, sum_of_ancestors(
            n, edges, nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
