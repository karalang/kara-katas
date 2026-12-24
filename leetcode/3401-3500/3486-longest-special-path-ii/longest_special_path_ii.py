#!/usr/bin/env python3
# LeetCode #3486: Longest Special Path II -- Python
# mirror of the star arm: iterative DFS keeping only
# the two largest previous-occurrence depths on the
# current root path; the window top is the
# second-largest prev plus one, since a window is
# special exactly when at most one prev reaches it.
# Exit frames restore the last depth and the old
# top two.


def longest_special_path_ii(edges, nums):
    n = len(nums)
    if n == 0:
        return [0, 0]
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    last = {}
    prefix = []
    top1 = -1
    top2 = -1
    best_len = 0
    best_nodes = 1
    # node, parent, depth, dist, stage, prev, old tops
    stack = [(0, -1, 0, 0, 0, -1, -1, -1)]
    while stack:
        node, parent, depth, dist, stage, prev, ot1, ot2 = stack.pop()
        if stage == 1:
            if prev < 0:
                last.pop(nums[node], None)
            else:
                last[nums[node]] = prev
            top1, top2 = ot1, ot2
            continue
        v = nums[node]
        prev = last.get(v, -1)
        ot1, ot2 = top1, top2
        if prev > top1:
            top2, top1 = top1, prev
        elif prev > top2:
            top2 = prev
        last[v] = depth
        if len(prefix) == depth:
            prefix.append(dist)
        else:
            prefix[depth] = dist
        left = top2 + 1
        cand = dist - prefix[left]
        nodes = depth - left + 1
        if cand > best_len or (cand == best_len and nodes < best_nodes):
            best_len, best_nodes = cand, nodes
        stack.append((node, parent, depth, dist, 1, prev, ot1, ot2))
        for to, w in reversed(adj[node]):
            if to != parent:
                stack.append((to, node, depth + 1, dist + w, 0, -1, -1, -1))
    return [best_len, best_nodes]


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        longest_special_path_ii([[0, 1, 1], [1, 2, 3], [1, 3, 1], [2, 4, 6], [4, 7, 2], [3, 5, 2], [3, 6, 5], [6, 8, 3]], [1, 1, 0, 3, 1, 2, 1, 1, 0]),
        longest_special_path_ii([[1, 0, 3], [0, 2, 4], [0, 3, 5]], [1, 1, 0, 2]),
        longest_special_path_ii([], [7]),
        longest_special_path_ii([], []),
        longest_special_path_ii([[0, 1, 5]], [2, 2]),
        longest_special_path_ii([[0, 1, 4], [1, 2, 6]], [1, 1, 1]),
        longest_special_path_ii([[0, 1, 10], [1, 2, 10], [2, 3, 10], [3, 4, 10]], [1, 2, 1, 3, 2]),
        longest_special_path_ii([[0, 1, 3], [1, 2, 4], [2, 3, 5]], [1, 2, 3, 1]),
        longest_special_path_ii([[0, 1, 9], [0, 2, 4], [2, 3, 5]], [1, 2, 3, 4]),
        longest_special_path_ii([[0, 1, 5], [1, 2, 5], [2, 3, 5]], [1, 2, 1, 2]),
        longest_special_path_ii([[0, 1, 2], [1, 2, 3], [2, 3, 4]], [7, 7, 7, 7]),
        longest_special_path_ii([[0, 1, 1], [1, 2, 2], [2, 3, 3], [3, 4, 4]], [1, 2, 3, 4, 5]),
        longest_special_path_ii([[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 100]], [1, 2, 3, 1, 2]),
        longest_special_path_ii([[0, 1, 1000000], [1, 2, 1000000]], [1, 2, 1]),
        longest_special_path_ii([[0, 1, 3], [0, 2, 7], [0, 3, 7]], [1, 1, 2, 3]),
        longest_special_path_ii([[0, 1, 10], [0, 2, 10]], [1, 2, 3]),
        longest_special_path_ii([[2, 1, 6], [1, 0, 4]], [1, 2, 3]),
        longest_special_path_ii([[0, 1, 1], [1, 2, 1], [2, 3, 50]], [5, 5, 6, 5]),
    ]
    print(" ".join(f"{x[0]},{x[1]}" for x in shown))
    # the big case: one 240-node tree from the LCG
    # (seed 1234567), each node i > 0 attached to a
    # uniform earlier parent with length 1..10, values
    # in 0..5. Both answer components fold in.
    seed = 1234567
    big_edges = []
    for i in range(1, 240):
        seed, r = next_random(seed)
        p = r % i
        seed, r = next_random(seed)
        big_edges.append([p, i, 1 + r % 10])
    big_nums = []
    for _i in range(240):
        seed, r = next_random(seed)
        big_nums.append(r % 6)
    big = longest_special_path_ii(big_edges, big_nums)
    check = fold_check(fold_check(0, big[0]), big[1])
    print(f"big case: checksum {check}")
    # 2000 random trees from the LCG (seed 3486): n in
    # 1..12, uniform earlier parents, lengths 1..10,
    # values in 0..3. Both components fold in.
    seed = 3486
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        edges = []
        for i in range(1, n):
            seed, r = next_random(seed)
            p = r % i
            seed, r = next_random(seed)
            edges.append([p, i, 1 + r % 10])
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 4)
        got = longest_special_path_ii(edges, nums)
        check = fold_check(check, got[0])
        check = fold_check(check, got[1])
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
