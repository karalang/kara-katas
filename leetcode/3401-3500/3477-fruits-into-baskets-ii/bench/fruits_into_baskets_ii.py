#!/usr/bin/env python3
# LeetCode #3477 bench -- Python: the star arm (a segment
# tree of basket capacities; each fruit descends to the
# leftmost leaf whose capacity fits it, or is unplaced
# when the root maximum is too small) on 50 random
# cases of n = 20000 from the LCG, fruits then baskets,
# values in 1..1000, scaled far beyond the n <= 100
# constraint so the work is measurable. The checksum
# folds in each unplaced count.


def num_of_unplaced_fruits(fruits, baskets):
    n = len(baskets)
    size = 1
    while size < n:
        size *= 2
    tree = [0] * (2 * size)
    for i in range(n):
        tree[size + i] = baskets[i]
    node = size - 1
    while node >= 1:
        tree[node] = max(tree[2 * node], tree[2 * node + 1])
        node -= 1
    unplaced = 0
    for fruit in fruits:
        if tree[1] < fruit:
            unplaced += 1
            continue
        node = 1
        while node < size:
            node *= 2
            if tree[node] < fruit:
                node += 1
        tree[node] = 0
        node //= 2
        while node >= 1:
            tree[node] = max(tree[2 * node], tree[2 * node + 1])
            node //= 2
    return unplaced


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3477
    check = 0
    for _c in range(50):
        fruits = []
        baskets = []
        for _i in range(20000):
            seed, r = next_random(seed)
            fruits.append(1 + r % 1000)
        for _i in range(20000):
            seed, r = next_random(seed)
            baskets.append(1 + r % 1000)
        check = (check * 131 + num_of_unplaced_fruits(fruits, baskets)) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
