#!/usr/bin/env python3
# LeetCode #1836: Remove Duplicates From an Unsorted Linked List --
# Python mirror of the ★ arm: count values in a dict, then keep, in
# order, the values occurring once. (The ★ arm walks a shared-node
# list for both passes; the mirror walks the list of values.)

def delete_duplicates_unsorted(vals):
    counts = {}
    for v in vals:
        counts[v] = counts.get(v, 0) + 1
    return [v for v in vals if counts[v] == 1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def drawn(n, hi, seed):
    arr = []
    for _ in range(n):
        seed, r = next_random(seed)
        arr.append(r % (hi + 1))
    return arr, seed


def show(vals):
    return "[" + ",".join(map(str, vals)) + "]"


def main():
    shown = [
        show(delete_duplicates_unsorted([1, 2, 3, 2])),
        show(delete_duplicates_unsorted([2, 1, 1, 2])),
        show(delete_duplicates_unsorted([3, 2, 2, 1, 3, 2, 4])),
        show(delete_duplicates_unsorted([])),
        show(delete_duplicates_unsorted([5])),
        show(delete_duplicates_unsorted([7, 7, 7])),
    ]
    print(" ".join(shown))
    seed = 1836
    big, seed = drawn(100000, 1000, seed)
    kept = delete_duplicates_unsorted(big)
    print(f"100000 numbers: {len(kept)} kept, sum {sum(kept)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 40
        arr, seed = drawn(n, 10, seed)
        got = delete_duplicates_unsorted(arr)
        total += len(got)
        check = (check * 131 + len(got)) % 1000000007
        for v in got:
            check = (check * 131 + v) % 1000000007
    print(f"2000 random cases: {total} kept in all, checksum {check}")


if __name__ == "__main__":
    main()
