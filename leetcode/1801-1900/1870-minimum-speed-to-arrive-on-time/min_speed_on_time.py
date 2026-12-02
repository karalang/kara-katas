# LeetCode #1870: Minimum Speed to Arrive on Time -- the ★ arm in Python


# the hours the trains take at `speed`: every train but the last waits for
# the next whole hour, the last arrives when it arrives
def hours_at(dist, speed):
    whole = sum((d + speed - 1) // speed for d in dist[:-1])
    return whole + dist[-1] / speed


def min_speed_on_time(dist, hour):
    lo, hi = 1, 10000000
    if hours_at(dist, hi) > hour:
        return -1
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_at(dist, mid) <= hour:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    trip = [1, 3, 2]
    print(f"{min_speed_on_time(trip, 6.0)} {min_speed_on_time(trip, 2.7)} {min_speed_on_time(trip, 1.9)}")
    print(" ".join(str(min_speed_on_time(d, h)) for d, h in [([1], 1.0), ([100000], 1.0), ([1, 1, 100000], 2.01), ([1, 1], 2.0), ([1, 1], 1.0), ([5, 3, 4, 6, 2, 2, 7], 10.92)]))
    long = [100000] * 100000
    print(f"the most: {min_speed_on_time(long, 1000000000.0)} {min_speed_on_time(long, 100000.0)} {min_speed_on_time(long, 99999.01)}")
    seed = 1870
    late = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        dist = [1 + next_random() % 20 for _ in range(n)]
        hundredths = 100 * (n - 1) + next_random() % (200 * n + 101)
        hour = hundredths / 100.0
        speed = min_speed_on_time(dist, hour)
        if speed == -1:
            late += 1
        check = (check * 31 + speed + 1) % 1000000007
    print(f"3000 random cases: {late} late at any speed, checksum {check}")


main()
