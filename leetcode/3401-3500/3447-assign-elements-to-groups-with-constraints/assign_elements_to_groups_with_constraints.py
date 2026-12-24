#!/usr/bin/env python3
# LeetCode #3447: Assign Elements to Groups with
# Constraints -- Python mirror of the star arm: a
# sieve over group sizes. Elements are scanned in
# index order, so the first element to claim a
# multiple is the smallest-index element dividing
# it; repeated values and values above the largest
# group are skipped. Each group then answers by
# one table lookup.


def assign_elements_to_groups_with_constraints(groups, elements):
    biggest = max((abs(g) for g in groups), default=0)
    best = [-1] * (biggest + 1)
    seen = set()
    first_positive = -1
    for j, x in enumerate(elements):
        if x >= 1:
            if first_positive < 0:
                first_positive = j
            if x <= biggest and x not in seen:
                seen.add(x)
                for y in range(x, biggest + 1, x):
                    if best[y] < 0:
                        best[y] = j
                if x == 1:
                    break
    best[0] = first_positive
    return [best[abs(g)] for g in groups]


def show(ans):
    return "[" + ",".join(str(x) for x in ans) + "]"


def fold_check(check, ans):
    for x in ans:
        check = (check * 131 + x + 1) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = assign_elements_to_groups_with_constraints
    shown = [
        show(f([8, 4, 3, 2, 4], [4, 2])),
        show(f([2, 3, 5, 7], [5, 3, 3])),
        show(f([10, 21, 30, 41], [2, 1])),
        show(f([12], [3, 2])),
        show(f([6], [4, 3, 3])),
        show(f([5, 100000], [100000, 5])),
        show(f([1, 2], [2, 1])),
        show(f([7, 11, 13], [2, 3, 5])),
        show(f([6, 10, 15], [5, 3, 2])),
        show(f([3, 4], [])),
        show(f([], [2])),
        show(f([100000, 99991, 1], [99991, 100000, 1])),
        show(f([36, 48, 49], [8, 9, 7])),
        show(f([12, 12, 18], [4, 6])),
    ]
    print(" ".join(shown))
    # the big case: 2000 groups and 2000 elements
    # (never 1), as in the Kara harness.
    big_groups = [1 + (i * 7919) % 100000 for i in range(2000)]
    big_elements = [2 + (j * 104729) % 99999 for j in range(2000)]
    big_ans = f(big_groups, big_elements)
    assigned = sum(1 for x in big_ans if x >= 0)
    print(f"big case: {len(big_ans)} groups, {assigned} assigned, "
          f"checksum {fold_check(0, big_ans)}")
    # 2000 random cases: 0..12 groups of 1..30 and
    # 0..12 elements of 1..15.
    seed = 3447
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = r % 13
        seed, r = next_random(seed)
        m = r % 13
        groups = []
        for _i in range(n):
            seed, r = next_random(seed)
            groups.append(1 + r % 30)
        elements = []
        for _j in range(m):
            seed, r = next_random(seed)
            elements.append(1 + r % 15)
        check = fold_check(check, f(groups, elements))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
