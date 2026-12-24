#!/usr/bin/env python3
# LeetCode #3424 bench -- Python: the star arm (the
# in-place zip sum against k plus the sorted zip
# sum) on 100 queries from the LCG, each two arrays
# of 20000 values in -100000..100000 with k drawn
# first per query as (draw % 2001) * 1000000, so
# both regimes occur. The checksum folds in each
# answer. Generation is inside the timed region.


def min_cost(arr, brr, k):
    inplace = sum(abs(a - b) for a, b in zip(arr, brr))
    sorted_cost = sum(abs(a - b) for a, b in zip(sorted(arr), sorted(brr)))
    return min(inplace, k + sorted_cost)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3424
    check = 0
    for _q in range(100):
        seed, r = next_random(seed)
        k = (r % 2001) * 1000000
        arr = []
        for _v in range(20000):
            seed, r = next_random(seed)
            arr.append(r % 200001 - 100000)
        brr = []
        for _v in range(20000):
            seed, r = next_random(seed)
            brr.append(r % 200001 - 100000)
        got = min_cost(arr, brr, k)
        check = (check * 131 + got) % 1000000007
    print(f"100 queries: checksum {check}")


if __name__ == "__main__":
    main()
