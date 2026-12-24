#!/usr/bin/env python3
# LeetCode #3540 bench -- Python: the star
# arm (prefix sums in both directions,
# O(1) per leg) on 6000 cases generated in
# the loop from the LCG (seed 3540). Each
# case has n = 1000 houses and 1000
# queries: the 1000 forward edges, then
# the 1000 backward edges, are each 1 + 3 *
# draw (draw = seed // 65536 after
# advancing seed = (seed * 1103515245 +
# 12345) % 2147483648, so edges lie in
# 1..=98302), and each query is draw %
# 1000, bumped by one modulo 1000 when it
# would repeat the previous house (house 0
# before the first query). Generation is
# inside the timed region. The checksum
# folds in every answer as check = (check *
# 131 + got) % 1000000007.


def min_time(forward, backward, queries):
    n = len(forward)
    pref_f = [0] * (n + 1)
    pref_b = [0] * (n + 1)
    for i in range(n):
        pref_f[i + 1] = pref_f[i] + forward[i]
        pref_b[i + 1] = pref_b[i] + backward[i]
    total_f = pref_f[n]
    total_b = pref_b[n]
    cur = 0
    total = 0
    for t in queries:
        if t >= cur:
            cost_f = pref_f[t] - pref_f[cur]
        else:
            cost_f = pref_f[t] + total_f - pref_f[cur]
        if cur >= t:
            cost_b = pref_b[cur + 1] - pref_b[t + 1]
        else:
            cost_b = (pref_b[cur + 1] + total_b
                      - pref_b[t + 1])
        total += min(cost_f, cost_b)
        cur = t
    return total


def main():
    seed = 3540
    check = 0
    for _case in range(6000):
        forward = []
        backward = []
        queries = []
        for _i in range(1000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            forward.append(1 + (seed // 65536) * 3)
        for _i in range(1000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            backward.append(1 + (seed // 65536) * 3)
        prev = 0
        for _i in range(1000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            q = (seed // 65536) % 1000
            if q == prev:
                q = (q + 1) % 1000
            queries.append(q)
            prev = q
        check = (check * 131
                 + min_time(forward, backward,
                            queries)) % 1000000007
    print(f"6000 cases: checksum {check}")


if __name__ == "__main__":
    main()
