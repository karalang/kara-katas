#!/usr/bin/env python3
# LeetCode #3486 bench -- Python: the star arm (DFS
# keeping the two largest previous-occurrence depths
# on the root path; window top is the second-largest
# prev plus one) on 50 trees of 20000 nodes from the
# LCG (seed 3486), each node i > 0 attached to a
# uniform earlier parent with length 1..10, values
# in 0..63. Generation is inside the timed region.
# The checksum folds in both answer components.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3486
    check = 0
    for _case in range(50):
        edges = []
        for i in range(1, 20000):
            seed, r = next_random(seed)
            p = r % i
            seed, r = next_random(seed)
            edges.append([p, i, 1 + r % 10])
        nums = []
        for _i in range(20000):
            seed, r = next_random(seed)
            nums.append(r % 64)
        got = longest_special_path_ii(edges, nums)
        check = (check * 131 + got[0]) % 1000000007
        check = (check * 131 + got[1]) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
