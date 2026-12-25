#!/usr/bin/env python3
# Bench for LeetCode #3608: the
# star arm on 8 cases generated in
# the loop. Each case has n =
# 20000 nodes and m = 30000 edges
# drawn from the LCG seeded 3608
# -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state
# // 65536 -- continuing across
# cases. First k is drawn uniform
# in 1..n. Then each edge draws u
# and v uniform in 0..n-1 and a
# time 1 + (draw * 32768 + draw) %
# 1000000000, two draws, so times
# lie in 1..1000000000.
# Generation is inside the timed
# region for every implementation.
# The sink folds every answer as
# check = (check * 131 + ans) %
# 1000000007 and prints "8 cases:
# checksum N".

def min_time(n, edges, k):
    if n <= 0 or k <= 1:
        return 0
    target = min(k, n)
    clean = [[u, v, t] for u, v, t in edges
             if 0 <= u < n and 0 <= v < n
             and u != v]
    clean.sort(key=lambda e: -e[2])
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    comps = n
    i = 0
    while i < len(clean):
        t = clean[i][2]
        j = i
        while j < len(clean) \
                and clean[j][2] == t:
            ru = find(clean[j][0])
            rv = find(clean[j][1])
            if ru != rv:
                if size[ru] < size[rv]:
                    parent[ru] = rv
                    size[rv] += size[ru]
                else:
                    parent[rv] = ru
                    size[ru] += size[rv]
                comps -= 1
            j += 1
        i = j
        if comps < target:
            return max(t, 0)
    return 0


def main():
    n = 20000
    m = 30000
    state = 3608
    check = 0
    for _case in range(8):
        state = (state * 1103515245 + 12345) \
            % 2147483648
        k = 1 + (state // 65536) % n
        edges = []
        for _e in range(m):
            state = (state * 1103515245
                     + 12345) % 2147483648
            u = (state // 65536) % n
            state = (state * 1103515245
                     + 12345) % 2147483648
            v = (state // 65536) % n
            state = (state * 1103515245
                     + 12345) % 2147483648
            hi = state // 65536
            state = (state * 1103515245
                     + 12345) % 2147483648
            lo = state // 65536
            edges.append(
                [u, v, 1 + (hi * 32768 + lo)
                 % 1000000000])
        ans = min_time(n, edges, k)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"8 cases: checksum {check}")


if __name__ == "__main__":
    main()
