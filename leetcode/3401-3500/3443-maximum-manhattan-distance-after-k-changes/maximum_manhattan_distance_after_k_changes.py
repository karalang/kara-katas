#!/usr/bin/env python3
# LeetCode #3443: Maximum Manhattan Distance After
# K Changes -- Python mirror of the star arm: one
# pass maintaining the four prefix counts, scoring
# each prefix as dist + 2 * min(k, minorities).
# Output is byte-identical to the Kara arms.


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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n):
    dirs = "NSEW"
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(dirs[r % 4])
    return seed, "".join(chars)


def main():
    shown = [
        maximum_manhattan_distance_after_k_changes("NWSE", 1),
        maximum_manhattan_distance_after_k_changes("NSWWEW", 3),
        maximum_manhattan_distance_after_k_changes("N", 0),
        maximum_manhattan_distance_after_k_changes("N", 1),
        maximum_manhattan_distance_after_k_changes("", 0),
        maximum_manhattan_distance_after_k_changes("NS", 0),
        maximum_manhattan_distance_after_k_changes("NS", 1),
        maximum_manhattan_distance_after_k_changes("NSEW", 0),
        maximum_manhattan_distance_after_k_changes("NSEW", 2),
        maximum_manhattan_distance_after_k_changes("SSSS", 2),
        maximum_manhattan_distance_after_k_changes("NENS", 1),
        maximum_manhattan_distance_after_k_changes("WWWWNNNN", 4),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: "NNNSEW" repeated 50 times (300
    # steps) with k = 1.
    big = "NNNSEW" * 50
    print(f"big case: length 300, k 1, answer {maximum_manhattan_distance_after_k_changes(big, 1)}")
    # 2000 random cases: 1..12 steps over N/S/E/W
    # and k in 0..3 (capped at n).
    seed = 3443
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        k = r % 4
        if k > n:
            k = n
        seed, s = random_string(seed, n)
        check = fold_check(check, maximum_manhattan_distance_after_k_changes(s, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
