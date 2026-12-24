#!/usr/bin/env python3
# LeetCode #1940: Longest Common Subsequence Between Sorted Arrays --
# Python mirror of the star arm: k-way pointers, advancing every
# head below the largest head and emitting when all heads agree.


def longest_common_subsequence(arrays):
    k = len(arrays)
    out = []
    if k == 0:
        return out
    ptr = [0] * k
    while True:
        top = None
        for i in range(k):
            if ptr[i] >= len(arrays[i]):
                return out
            head = arrays[i][ptr[i]]
            if top is None or head > top:
                top = head
        all_equal = True
        for i in range(k):
            if arrays[i][ptr[i]] < top:
                ptr[i] += 1
                all_equal = False
        if all_equal:
            out.append(top)
            for i in range(k):
                ptr[i] += 1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def big_case(seed):
    arrays = []
    for _ in range(24):
        a = []
        for v in range(20000):
            seed, r = next_random(seed)
            if v % 10 == 0 or r % 3 == 0:
                a.append(v)
        arrays.append(a)
    return seed, arrays


def random_case(seed):
    seed, r = next_random(seed)
    k = 1 + r % 5
    seed, r = next_random(seed)
    hi = 5 + r % 35
    arrays = []
    for _ in range(k):
        a = []
        for v in range(hi):
            seed, r = next_random(seed)
            if r % 3 == 0:
                a.append(v)
        arrays.append(a)
    return seed, arrays


def fold_result(check, result):
    c = (check * 131 + len(result)) % 1000000007
    for x in result:
        c = (c * 131 + x) % 1000000007
    return c


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    shown = [
        longest_common_subsequence([[2, 5, 8], [1, 2, 8, 9]]),
        longest_common_subsequence([[1, 4, 7], [1, 2, 4, 7], [1, 4, 6]]),
        longest_common_subsequence([[1, 3], [2, 4]]),
        longest_common_subsequence([[7]]),
        longest_common_subsequence([[1, 2, 3]]),
        longest_common_subsequence([[], [1, 2]]),
        longest_common_subsequence([[1, 2, 3], [1, 2, 3], [1, 2, 3]]),
        longest_common_subsequence([[-5, 0, 5], [-5, 5, 9], [-1, 0, 5]]),
        longest_common_subsequence([[1, 2], [2, 3], [3, 4]]),
        longest_common_subsequence([[10, 20, 30], [20]]),
    ]
    print(" | ".join(show(v) for v in shown))
    seed = 1940
    seed, big = big_case(seed)
    total = sum(len(a) for a in big)
    result = longest_common_subsequence(big)
    print(f"big case: 24 arrays, {total} elements, result {len(result)} values, checksum {fold_result(0, result)}")
    check = 0
    nonempty = 0
    for _ in range(2000):
        seed, case = random_case(seed)
        got = longest_common_subsequence(case)
        if got:
            nonempty += 1
        check = fold_result(check, got)
    print(f"2000 random cases: {nonempty} nonempty, checksum {check}")


if __name__ == "__main__":
    main()
