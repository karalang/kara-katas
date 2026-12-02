# LeetCode #2594: Minimum Time to Repair Cars -- the ★ arm in Python,
# benched: the same binary search with `math.isqrt` and the same workload
# as repair.kara.
from math import isqrt


def repairable(ranks, t):
    done = 0
    for r in ranks:
        done += isqrt(t // r)
    return done


def repair_cars(ranks, cars):
    lo, hi = 1, min(ranks) * cars * cars
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if repairable(ranks, mid) >= cars:
            hi = mid
        else:
            lo = mid + 1
    return lo


seed = 2594


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    teams = [[next_random() % 100 + 1 for _ in range(10000)] for _ in range(4)]
    count = len(teams)
    check = 0
    for pass_ in range(20):
        for t in range(count):
            at = next_random() % 10000
            teams[t][at] = next_random() % 100 + 1
        start = check % count
        for i in range(count):
            check = (check * 31 + repair_cars(teams[(start + i) % count], 1000000) + pass_) % 1000000007
    print(f"20 passes over 4 teams of 10000 mechanics, 10^6 cars: checksum {check}")


main()
