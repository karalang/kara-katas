#!/usr/bin/env python3
# LeetCode #1940 bench -- Python: the star arm (k-way pointers) on
# 30 rounds of 8 sorted arrays over the candidates 0..20000: every
# 10th value is planted in all 8 arrays and each other candidate is
# kept when its LCG draw is even, so each array holds about 11000
# values and the common subsequence holds the 2000 planted values
# plus whatever filler all 8 arrays happened to keep. Each round's
# result (length, then elements) folds into the checksum.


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


def bench_case(seed):
    arrays = []
    for _ in range(8):
        a = []
        for v in range(20000):
            seed, r = next_random(seed)
            if v % 10 == 0 or r % 2 == 0:
                a.append(v)
        arrays.append(a)
    return seed, arrays


def main():
    seed = 1940
    check = 0
    for _ in range(30):
        seed, case = bench_case(seed)
        result = longest_common_subsequence(case)
        check = (check * 131 + len(result)) % 1000000007
        for x in result:
            check = (check * 131 + x) % 1000000007
    print(f"30 rounds of 8 sorted arrays over 0..20000: checksum {check}")


if __name__ == "__main__":
    main()
