#!/usr/bin/env python3
# LeetCode #3543 bench -- Python: the star
# arm (boolean (node, sum) DP iterated
# exactly k steps) on 80 DAGs generated
# in the loop from the LCG (seed 3543).
# Each case has n = 100: a backbone chain
# i -> i + 1 whose weights 1..=10 are
# drawn first (so 20-edge walks certainly
# exist), then for each pair j >= i + 2
# one draw, an edge i -> j when the draw
# is 0 mod 24, weight from the next draw
# -- about 300 edges, no duplicates, DAG
# by label order. The arm is asked
# k = 20, t = 600; generation is inside
# the timed region. Rows of the boolean
# table are Python ints used as bitmasks
# of reachable sums, so extending along
# an edge is a shift and an or; the mask
# keeps sums below width = min(t, 10k+1),
# which is the strict "total < t" rule.
# The checksum folds in every answer as
# check = (check * 131 + got + 1) %
# 1000000007.


def max_weight(n, edges, k, t):
    if k == 0:
        return 0
    width = min(t, 10 * k + 1)
    mask = (1 << width) - 1
    cur = [1] * n
    for _step in range(k):
        nxt = [0] * n
        for u, v, w in edges:
            nxt[v] |= (cur[u] << w) & mask
        cur = nxt
    reach = 0
    for row in cur:
        reach |= row
    return reach.bit_length() - 1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 100
    seed = 3543
    check = 0
    for _case in range(80):
        edges = []
        for i in range(n - 1):
            seed, draw = next_random(seed)
            edges.append([i, i + 1, 1 + draw % 10])
        for i in range(n):
            for j in range(i + 2, n):
                seed, draw = next_random(seed)
                if draw % 24 == 0:
                    seed, draw = next_random(seed)
                    edges.append(
                        [i, j, 1 + draw % 10])
        got = max_weight(n, edges, 20, 600)
        check = (check * 131 + got + 1) % 1000000007
    print(f"80 cases: checksum {check}")


if __name__ == "__main__":
    main()
