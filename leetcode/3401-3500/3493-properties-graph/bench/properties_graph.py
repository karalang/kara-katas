#!/usr/bin/env python3
# LeetCode #3493 bench -- Python: the star arm
# (union-find over per-row value sets, each pair
# tested by iterating the smaller set and counting
# members of the larger, stopping at k) on 50
# random instances of n = 100, m = 100, values in
# 1..=100, k = 48 from the LCG (seed 3493). Rows
# hold ~64 distinct values and share ~40, so k = 48
# sits above the typical common count: most pairs
# scan the whole smaller set and only a few
# percent are edges, leaving a nontrivial component
# count per case. Generation is inside the timed
# region. The checksum folds in each answer.


def find_root(parent, x):
    if parent[x] == x:
        return x
    root = find_root(parent, parent[x])
    parent[x] = root
    return root


def shares_at_least(sets, i, j, k):
    count = 0
    if len(sets[i]) <= len(sets[j]):
        smaller, larger = sets[i], sets[j]
    else:
        smaller, larger = sets[j], sets[i]
    for v in smaller:
        if v in larger:
            count += 1
            if count >= k:
                return True
    return False


def number_of_components(properties, k):
    n = len(properties)
    sets = [set(row) for row in properties]
    parent = list(range(n))
    components = n
    for i in range(n):
        for j in range(i + 1, n):
            if shares_at_least(sets, i, j, k):
                ri = find_root(parent, i)
                rj = find_root(parent, j)
                if ri != rj:
                    parent[ri] = rj
                    components -= 1
    return components


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3493
    check = 0
    for _case in range(50):
        properties = []
        for _i in range(100):
            row = []
            for _j in range(100):
                seed, r = next_random(seed)
                row.append(1 + r % 100)
            properties.append(row)
        check = (check * 131 + number_of_components(properties, 48)) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
