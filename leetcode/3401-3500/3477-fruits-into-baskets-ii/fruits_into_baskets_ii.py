#!/usr/bin/env python3
# LeetCode #3477: Fruits Into Baskets II -- Python
# mirror of the star arm: a segment tree of basket
# capacities storing each segment's maximum; each
# fruit descends to the leftmost leaf whose capacity
# fits it (left child whenever its maximum fits), or
# is unplaced when the root maximum is too small.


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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        num_of_unplaced_fruits([4, 2, 5], [3, 5, 4]),
        num_of_unplaced_fruits([3, 6, 1], [6, 4, 7]),
        num_of_unplaced_fruits([1], [1]),
        num_of_unplaced_fruits([2], [1]),
        num_of_unplaced_fruits([1], [1000]),
        num_of_unplaced_fruits([1000], [999]),
        num_of_unplaced_fruits([5, 5], [5, 4]),
        num_of_unplaced_fruits([5, 4], [4, 5]),
        num_of_unplaced_fruits([4, 5], [4, 5]),
        num_of_unplaced_fruits([5, 4], [5, 4]),
        num_of_unplaced_fruits([3, 3, 3], [3, 3, 3]),
        num_of_unplaced_fruits([3, 3, 3], [2, 2, 2]),
        num_of_unplaced_fruits([1, 2, 3], [3, 2, 1]),
        num_of_unplaced_fruits([3, 2, 1], [3, 2, 1]),
        num_of_unplaced_fruits([2, 1], [1, 2]),
        num_of_unplaced_fruits([1, 2], [1, 2]),
        num_of_unplaced_fruits([10, 1, 10], [10, 10, 1]),
        num_of_unplaced_fruits([10, 10, 1], [10, 10, 1]),
        num_of_unplaced_fruits([7, 7, 7, 7], [7, 6, 7, 6]),
        num_of_unplaced_fruits([1000, 1, 1000], [1000, 1000, 1]),
        num_of_unplaced_fruits([1, 1000], [1000, 1]),
        num_of_unplaced_fruits([2, 3, 4], [4, 3, 2]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 100 (the constraint maximum),
    # fruits[i] = (i * 2654435761) % 1000 + 1,
    # baskets[i] = ((i + 37) * 3266489917) % 1000 + 1.
    fruits = [(i * 2654435761) % 1000 + 1 for i in range(100)]
    baskets = [((i + 37) * 3266489917) % 1000 + 1 for i in range(100)]
    print(f"big case: {num_of_unplaced_fruits(fruits, baskets)}")
    # 2000 random cases from the LCG, within the
    # constraints: n in 1..100, fruits then baskets,
    # values in 1..1000, drawn in that order.
    seed = 3477
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 100
        fruits = []
        baskets = []
        for _i in range(n):
            seed, r = next_random(seed)
            fruits.append(1 + r % 1000)
        for _i in range(n):
            seed, r = next_random(seed)
            baskets.append(1 + r % 1000)
        check = fold_check(check, num_of_unplaced_fruits(fruits, baskets))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
