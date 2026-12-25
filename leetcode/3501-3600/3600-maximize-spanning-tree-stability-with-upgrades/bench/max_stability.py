#!/usr/bin/env python3
# Bench for LeetCode #3600: the star
# arm on 80 cases generated in the
# loop. Each case has n = 600 nodes
# and m = 2400 edges drawn from the
# LCG seeded 3600 -- state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state // 65536 -- continuing
# across cases. First k is drawn
# uniform in 0..50. Then a chain of
# 599 edges (i, i + 1), each with
# strength 1 + draw % 100000 (so
# 1..32768, the draw range) and must
# with probability 1/8, which keeps
# the graph connected and the must
# edges acyclic. Then 1801 random
# optional edges: u uniform in
# 0..599, v = (u + 1 + draw % 599) %
# 600 so v != u, strength as above.
# Generation is inside the timed
# region for every implementation.
# The sink folds every answer as
# check = (check * 131 + ans + 2) %
# 1000000007 and prints "80 cases:
# checksum N".


def max_stability(n, edges, k):
    if n < 2 or k < 0 or not edges:
        return -1
    must = [e for e in edges if e[3] == 1]
    if must:
        hi = min(e[2] for e in must)
    else:
        hi = 2 * max(e[2] for e in edges)

    def feasible(lim):
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        unions = 0
        for u, v, s, m in edges:
            if m == 1:
                if s < lim:
                    return False
                ru, rv = find(u), find(v)
                if ru == rv:
                    return False
                parent[ru] = rv
                unions += 1
        for u, v, s, m in edges:
            if m != 1 and s >= lim:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
                    unions += 1
        used = 0
        for u, v, s, m in edges:
            if m != 1 and s < lim <= 2 * s:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
                    unions += 1
                    used += 1
                    if used > k:
                        return False
        return unions == n - 1

    lo, ans = 1, -1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if feasible(mid):
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans


def main():
    state = 3600
    check = 0
    for _case in range(80):
        state = (state * 1103515245 + 12345) \
            % 2147483648
        k = (state // 65536) % 51
        edges = []
        for i in range(599):
            state = (state * 1103515245
                     + 12345) % 2147483648
            s = 1 + (state // 65536) % 100000
            state = (state * 1103515245
                     + 12345) % 2147483648
            must = 1 if (state // 65536) % 8 == 0 else 0
            edges.append([i, i + 1, s, must])
        for _e in range(1801):
            state = (state * 1103515245
                     + 12345) % 2147483648
            u = (state // 65536) % 600
            state = (state * 1103515245
                     + 12345) % 2147483648
            v = (u + 1
                 + (state // 65536) % 599) % 600
            state = (state * 1103515245
                     + 12345) % 2147483648
            s = 1 + (state // 65536) % 100000
            edges.append([u, v, s, 0])
        ans = max_stability(600, edges, k)
        check = (check * 131 + ans + 2) \
            % 1000000007
    print(f"80 cases: checksum {check}")


if __name__ == "__main__":
    main()
