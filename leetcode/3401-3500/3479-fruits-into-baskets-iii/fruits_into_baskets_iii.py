#!/usr/bin/env python3
# LeetCode #3479: Fruits Into Baskets III -- Python
# mirror of the star arm: an iterative segment tree of
# basket-capacity maxima; descend preferring the left
# child that can hold the fruit to land on the leftmost
# fitting basket, zero it, and refresh maxima upward.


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
        num_of_unplaced_fruits([1], [1000000000]),
        num_of_unplaced_fruits([1000000000], [999999999]),
        num_of_unplaced_fruits([5, 5], [5, 5]),
        num_of_unplaced_fruits([5, 6], [6, 5]),
        num_of_unplaced_fruits([6, 5], [6, 5]),
        num_of_unplaced_fruits([3, 3, 3], [2, 2, 2]),
        num_of_unplaced_fruits([1, 1, 1], [9, 9, 9]),
        num_of_unplaced_fruits([2, 1], [1, 2]),
        num_of_unplaced_fruits([4, 4, 4], [4, 3, 4]),
        num_of_unplaced_fruits([1, 2, 3, 4], [4, 3, 2, 1]),
        num_of_unplaced_fruits([4, 3, 2, 1], [4, 3, 2, 1]),
        num_of_unplaced_fruits([10, 1, 10], [10, 10, 1]),
        num_of_unplaced_fruits([1, 10], [10, 1]),
        num_of_unplaced_fruits([7, 7, 1], [7, 1, 7]),
        num_of_unplaced_fruits([8, 2, 8, 2], [2, 8, 2, 8]),
        num_of_unplaced_fruits([9, 1, 9], [9, 9, 8]),
        num_of_unplaced_fruits([2, 2, 1], [1, 2, 2]),
        num_of_unplaced_fruits([1000000000, 1], [1000000000, 1000000000]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 5000 (sized so the brute arm's
    # O(n^2) scan stays feasible on the same harness),
    # fruits[i] = (i * 2654435761) % 1000000000 + 1,
    # baskets[i] = (i * 3266489917 + 12345) % 1000000000 + 1.
    fruits = [(i * 2654435761) % 1000000000 + 1 for i in range(5000)]
    baskets = [(i * 3266489917 + 12345) % 1000000000 + 1 for i in range(5000)]
    print(f"big case: {num_of_unplaced_fruits(fruits, baskets)}")
    # 2000 random cases from the LCG, within the
    # constraints: n in 1..60, then fruits and baskets
    # with values in 1..30, drawn in that order.
    seed = 3479
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 60
        fruits = []
        for _i in range(n):
            seed, r = next_random(seed)
            fruits.append(1 + r % 30)
        baskets = []
        for _i in range(n):
            seed, r = next_random(seed)
            baskets.append(1 + r % 30)
        check = fold_check(check, num_of_unplaced_fruits(fruits, baskets))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
