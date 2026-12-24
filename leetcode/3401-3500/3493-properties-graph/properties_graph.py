#!/usr/bin/env python3
# LeetCode #3493: Properties Graph -- Python
# mirror of the star arm: union-find over per-row
# value sets, each pair tested by iterating the
# smaller set and counting members of the larger,
# stopping as soon as the count reaches k.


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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_properties(seed, n, m, val_mod):
    properties = []
    for _i in range(n):
        row = []
        for _j in range(m):
            seed, r = next_random(seed)
            row.append(1 + r % val_mod)
        properties.append(row)
    return seed, properties


def main():
    shown = [
        number_of_components([[1, 2], [1, 1], [3, 4], [4, 5], [5, 6], [7, 7]], 1),
        number_of_components([[1, 2, 3], [2, 3, 4], [4, 3, 5]], 2),
        number_of_components([[1, 1], [1, 1]], 2),
        number_of_components([[5]], 1),
        number_of_components([[1, 2], [3, 4], [5, 6]], 1),
        number_of_components([[1, 2], [1, 3], [1, 4]], 1),
        number_of_components([[1, 1, 1], [1, 2, 2]], 2),
        number_of_components([[1, 1, 1], [1, 2, 2]], 1),
        number_of_components([[1, 1, 2], [1, 2, 2]], 3),
        number_of_components([[1, 2], [2, 3], [3, 4], [4, 5]], 1),
        number_of_components([[1, 2, 9], [2, 3, 9], [3, 4, 9]], 2),
        number_of_components([[1, 2, 9], [2, 3, 9], [3, 4, 9]], 3),
        number_of_components([[1, 2, 3], [1, 2, 4]], 2),
        number_of_components([[1, 2, 3], [1, 2, 4]], 3),
        number_of_components([[7, 7, 7], [7, 7, 7]], 1),
        number_of_components([[1, 2], [1, 3], [4, 5], [4, 6]], 1),
        number_of_components([[1, 2], [1, 2], [9, 9]], 2),
        number_of_components([[3], [3], [3]], 1),
        number_of_components([[1], [2], [3]], 1),
        number_of_components([[1, 2, 3], [4, 5, 6], [1, 4, 7]], 1),
        number_of_components([[1, 2], [3, 4], [1, 2]], 2),
        number_of_components([[1, 2, 3, 4], [1, 2, 5, 6], [3, 4, 5, 6]], 2),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 100, m = 100, values in
    # 1..=100 from the LCG (seed 1234567), with k
    # drawn first in 40..=54 -- near the typical
    # distinct-common count (~40) for rows this size,
    # so roughly half the pairs are edges and the
    # component count is nontrivial. The checksum
    # folds in the answer.
    seed, r = next_random(1234567)
    k = 40 + r % 15
    seed, properties = random_properties(seed, 100, 100, 100)
    print(f"big case: checksum {fold_check(0, number_of_components(properties, k))}")
    # 1000 random cases from the LCG (seed 3493),
    # within the constraints: n in 1..=8 and m in
    # 1..=6 and k in 1..=m drawn first, then values
    # in 1..=5 -- few values, so duplicates within a
    # row, exact-threshold pairs and isolated rows
    # are all common.
    seed = 3493
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        seed, r = next_random(seed)
        m = 1 + r % 6
        seed, r = next_random(seed)
        k = 1 + r % m
        seed, properties = random_properties(seed, n, m, 5)
        check = fold_check(check, number_of_components(properties, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
