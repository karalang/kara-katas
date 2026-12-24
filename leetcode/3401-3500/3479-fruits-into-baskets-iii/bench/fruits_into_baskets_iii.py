#!/usr/bin/env python3
# LeetCode #3479 bench -- Python: the star arm
# (iterative segment tree of basket-capacity maxima,
# descending to the leftmost fitting basket) on 10
# random cases of n = 20000 from the LCG, fruits then
# baskets with values in 1..1000000000. The checksum
# folds in each answer.


def num_of_unplaced_fruits(fruits, baskets):
    n = len(baskets)
    size = 1
    while size < n:
        size *= 2
    tree = [0] * (2 * size)
    tree[size:size + n] = baskets
    for node in range(size - 1, 0, -1):
        tree[node] = max(tree[2 * node], tree[2 * node + 1])
    unplaced = 0
    for fruit in fruits:
        if tree[1] < fruit:
            unplaced += 1
        else:
            at = 1
            while at < size:
                at *= 2
                if tree[at] < fruit:
                    at += 1
            tree[at] = 0
            at //= 2
            while at >= 1:
                tree[at] = max(tree[2 * at], tree[2 * at + 1])
                if at == 1:
                    break
                at //= 2
    return unplaced


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3479
    check = 0
    for _c in range(10):
        fruits = []
        for _i in range(20000):
            seed, r = next_random(seed)
            fruits.append(1 + r % 1000000000)
        baskets = []
        for _i in range(20000):
            seed, r = next_random(seed)
            baskets.append(1 + r % 1000000000)
        check = (check * 131 + num_of_unplaced_fruits(fruits, baskets)) % 1000000007
    print(f"10 random cases: checksum {check}")


if __name__ == "__main__":
    main()
