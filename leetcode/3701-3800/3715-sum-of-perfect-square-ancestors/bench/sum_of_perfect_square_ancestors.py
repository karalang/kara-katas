# Bench for LeetCode #3715: the star arm
# on 50 cases generated in the loop, each
# a 3000-node random recursive tree
# (parent of i drawn from 0..i, edge
# direction drawn) with values from a
# 20-value pool, from the LCG seeded
# 3715 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state //
# 65536), continuing across cases. Each
# case sieves smallest prime factors,
# reduces values to squarefree kernels
# and runs the iterative DFS path dict;
# generation is inside the timed region
# for every implementation. The sink
# folds each answer with fold(check,
# ans) = (check * 131 + ans) %
# 1000000007 and prints "50 cases:
# checksum N".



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


def main():
    pool = [1, 2, 3, 4, 6, 8, 9, 12, 16, 18,
            25, 27, 32, 36, 49, 50, 72, 98,
            100, 192]
    seed = 3715
    check = 0
    for _ in range(50):
        edges = []
        for i in range(1, 3000):
            seed = (seed * 1103515245 + 12345) \
                % 2147483648
            parent = seed // 65536 % i
            seed = (seed * 1103515245 + 12345) \
                % 2147483648
            if seed // 65536 % 2 == 0:
                edges.append([parent, i])
            else:
                edges.append([i, parent])
        nums = []
        for _t in range(3000):
            seed = (seed * 1103515245 + 12345) \
                % 2147483648
            nums.append(
                pool[seed // 65536 % len(pool)])
        check = (check * 131
                 + sum_of_ancestors(3000, edges,
                                    nums)) \
            % 1000000007
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
