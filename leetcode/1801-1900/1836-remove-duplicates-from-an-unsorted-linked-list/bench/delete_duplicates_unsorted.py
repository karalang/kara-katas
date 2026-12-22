#!/usr/bin/env python3
# LeetCode #1836 bench -- Python: the star arm's counting pass with
# a dict on 200 rounds of 100000 numbers from 0 to 10000, drawn
# from the LCG. The sink folds each round's kept length + kept sum.

def delete_duplicates_unsorted(vals):
    counts = {}
    for v in vals:
        counts[v] = counts.get(v, 0) + 1
    return [v for v in vals if counts[v] == 1]


def main():
    seed = 1836
    check = 0
    for _ in range(200):
        arr = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            arr.append((seed // 65536) % 10001)
        kept = delete_duplicates_unsorted(arr)
        check = (check * 131 + len(kept) + sum(kept)) % 1000000007
    print(f"200 rounds of 100000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
