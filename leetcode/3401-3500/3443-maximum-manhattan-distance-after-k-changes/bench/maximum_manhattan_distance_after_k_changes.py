#!/usr/bin/env python3
# LeetCode #3443 bench -- Python: the star arm
# (prefix counts, dist + 2 * min(k, minorities)
# per prefix) on 500 random walks from the LCG:
# 8000..12000 steps over N/S/E/W and k in 0..n.
# The checksum folds in each case's answer.
# Generation is inside the timed region.


def maximum_manhattan_distance_after_k_changes(s, k):
    north = south = east = west = 0
    best = 0
    for ch in s:
        if ch == "N":
            north += 1
        elif ch == "S":
            south += 1
        elif ch == "E":
            east += 1
        else:
            west += 1
        dist = abs(north - south) + abs(east - west)
        minorities = min(north, south) + min(east, west)
        candidate = dist + 2 * min(k, minorities)
        if candidate > best:
            best = candidate
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    dirs = "NSEW"
    seed = 3443
    check = 0
    for _case in range(500):
        seed, r = next_random(seed)
        n = 8000 + r % 4001
        seed, r = next_random(seed)
        k = r % (n + 1)
        chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            chars.append(dirs[r % 4])
        s = "".join(chars)
        check = (check * 131 + maximum_manhattan_distance_after_k_changes(s, k)) % 1000000007
    print(f"500 queries: checksum {check}")


if __name__ == "__main__":
    main()
