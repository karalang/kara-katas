#!/usr/bin/env python3
# LeetCode #3425: Longest Special Path -- Python
# mirror of the star arm: an iterative DFS from the
# root carrying a sliding window over the current
# root path. prefix[d] is the distance from the root
# to depth d and last maps each value to its deepest
# depth on the current path; entering a node whose
# value last occurred at depth p moves left to
# p + 1, and the candidate ending here is the whole
# window. Exit frames restore the previous last
# depth and the old left on backtrack.


def longest_special_path(edges, nums):
    n = len(nums)
    if n == 0:
        return [0, 0]
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    last = {}
    prefix = []
    left = 0
    best = [0, 1]
    # frame: node, parent, depth, dist, stage, prev_last, old_left
    stack = [(0, -1, 0, 0, 0, -1, 0)]
    while stack:
        node, parent, depth, dist, stage, prev, old_left = stack.pop()
        if stage == 1:
            if prev < 0:
                del last[nums[node]]
            else:
                last[nums[node]] = prev
            left = old_left
            continue
        v = nums[node]
        prev = last.get(v, -1)
        old_left = left
        if prev + 1 > left:
            left = prev + 1
        last[v] = depth
        if len(prefix) == depth:
            prefix.append(dist)
        else:
            prefix[depth] = dist
        cand = dist - prefix[left]
        nodes = depth - left + 1
        if cand > best[0] or (cand == best[0] and nodes < best[1]):
            best = [cand, nodes]
        stack.append((node, parent, depth, dist, 1, prev, old_left))
        for to, w in reversed(adj[node]):
            if to != parent:
                stack.append((to, node, depth + 1, dist + w, 0, -1, 0))
    return best


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        longest_special_path([[0, 1, 2], [1, 2, 3], [1, 3, 5], [1, 4, 4], [2, 5, 6]], [2, 1, 2, 1, 3, 1]),
        longest_special_path([[1, 0, 8]], [2, 2]),
        longest_special_path([], [5]),
        longest_special_path([[0, 1, 3], [1, 2, 4]], [1, 2, 3]),
        longest_special_path([[0, 1, 5], [1, 2, 5]], [7, 7, 7]),
        longest_special_path([[0, 1, 10], [1, 2, 10]], [1, 2, 1]),
        longest_special_path([[0, 1, 5], [0, 2, 2], [2, 3, 3]], [1, 2, 3, 4]),
        longest_special_path([[0, 1, 100], [0, 2, 40], [2, 3, 40]], [1, 1, 2, 3]),
        longest_special_path([[0, 1, 1], [1, 2, 100], [2, 3, 100]], [1, 2, 3, 1]),
        longest_special_path([[0, 1, 1], [0, 2, 9], [0, 3, 4], [0, 4, 9]], [1, 2, 3, 4, 5]),
        longest_special_path([[0, 1, 1000000], [1, 2, 1000000]], [1, 2, 3]),
        longest_special_path([[2, 1, 7], [1, 0, 7], [3, 2, 7]], [4, 3, 2, 1]),
        longest_special_path([[0, 1, 10], [1, 2, 10], [2, 3, 10]], [1, 2, 2, 3]),
        longest_special_path([[0, 1, 6], [1, 2, 6], [0, 3, 12]], [1, 2, 3, 4]),
        longest_special_path([[0, 1, 3], [1, 2, 3], [2, 3, 3], [3, 4, 3]], [1, 2, 3, 1, 2]),
        longest_special_path([], []),
    ]
    print(" ".join(f"{x[0]},{x[1]}" for x in shown))
    # the big case: a 300-node chain, edge i - 1 -- i
    # of length (i % 7) + 1 and nums[i] = i % 50.
    big_edges = []
    big_nums = []
    for i in range(300):
        big_nums.append(i % 50)
        if i > 0:
            big_edges.append([i - 1, i, i % 7 + 1])
    big = longest_special_path(big_edges, big_nums)
    print(f"big case: {big[0]} {big[1]}")
    # 2000 random trees: n in 1..12, each node i > 0
    # attached to a uniform earlier parent with length
    # 1..10, values in 0..3 so duplicates are common.
    seed = 3425
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        edges = []
        for i in range(1, n):
            seed, r = next_random(seed)
            p = r % i
            seed, r = next_random(seed)
            edges.append([p, i, 1 + r % 10])
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r % 4)
        got = longest_special_path(edges, nums)
        check = fold_check(check, got[0])
        check = fold_check(check, got[1])
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
