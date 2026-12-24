#!/usr/bin/env python3
# LeetCode #3425 bench -- Python: the star arm
# (sliding-window DFS with a last-occurrence dict and
# root-distance prefixes) on 50 trees from the LCG,
# each 20000 nodes: nums[i] in 0..63, and node i > 0
# attached to a uniform earlier parent with length
# 1..10. Both answer components fold into the
# checksum. Generation is inside the timed region.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3425
    check = 0
    for _q in range(50):
        edges = []
        nums = []
        for i in range(20000):
            seed, r = next_random(seed)
            nums.append(r % 64)
            if i > 0:
                seed, r = next_random(seed)
                p = r % i
                seed, r = next_random(seed)
                edges.append([p, i, 1 + r % 10])
        got = longest_special_path(edges, nums)
        check = (check * 131 + got[0]) % 1000000007
        check = (check * 131 + got[1]) % 1000000007
    print(f"50 queries: checksum {check}")


if __name__ == "__main__":
    main()
