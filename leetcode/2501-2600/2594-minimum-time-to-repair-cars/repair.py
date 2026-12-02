# LeetCode #2594: Minimum Time to Repair Cars -- Python mirror of the ★
# arm (repair.kara): binary search the least time t in which the
# mechanics, each repairing isqrt(t / r) cars, cover every car.
from math import isqrt


def repairable(ranks, t):
    return sum(isqrt(t // r) for r in ranks)


def repair_cars(ranks, cars):
    lo, hi = 1, min(ranks) * cars * cars
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if repairable(ranks, mid) >= cars:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---- test harness ---------------------------------------------------------

seed = 2594


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [
        ([4, 2, 3, 1], 10),
        ([5, 1, 8], 6),
        ([1], 1),
        ([100], 1),
        ([1, 1], 10),
        ([100], 1000000),
    ]
    for ranks, cars in fixed:
        print(f"{show(ranks)}, {cars} cars -> {repair_cars(ranks, cars)}")
    print(f"ranks 1 to 100, 100000 cars -> {repair_cars(list(range(1, 101)), 100000)}")
    for count, most, top, fleet in [(2000, 6, 10, 20), (20, 100, 100, 10000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most + 1
            ranks = [next_random() % top + 1 for _ in range(n)]
            cars = next_random() % fleet + 1
            answer = repair_cars(ranks, cars)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} teams of up to {most} ranked to {top}, up to {fleet} cars: total {total}, checksum {check}")


main()
