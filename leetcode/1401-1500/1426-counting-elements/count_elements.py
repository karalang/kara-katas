#!/usr/bin/env python3
# LeetCode #1426: Counting Elements -- Python mirror of the ★ arm:
# every value in a set, then count elements whose successor is in it.

def count_elements(arr):
    seen = set(arr)
    return sum(1 for x in arr if x + 1 in seen)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def drawn(n, hi, seed):
    arr = []
    for _ in range(n):
        seed, r = next_random(seed)
        arr.append(r % (hi + 1))
    return arr, seed


def main():
    shown = [
        count_elements([1, 2, 3]),
        count_elements([1, 1, 3, 3, 5, 5, 7, 7]),
        count_elements([1, 3, 2, 3, 5, 0]),
        count_elements([1, 1, 2, 2]),
        count_elements([0]),
        count_elements([1000, 1001]),
    ]
    print(" ".join(map(str, shown)))
    seed = 1426
    big, seed = drawn(100000, 1000, seed)
    print(f"100000 numbers: {count_elements(big)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 40
        arr, seed = drawn(n, 10, seed)
        got = count_elements(arr)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
