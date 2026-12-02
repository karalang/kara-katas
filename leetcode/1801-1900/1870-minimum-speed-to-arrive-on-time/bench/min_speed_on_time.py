# LeetCode #1870: Minimum Speed to Arrive on Time -- the bench in Python:
# the same ★ algorithm and workload as min_speed_on_time.kara.


def hours_at(dist, speed):
    whole = 0
    for d in dist[:-1]:
        whole += (d + speed - 1) // speed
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


seed = 1870


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = [[1 + next_random() % 100000 for _ in range(1000)] for _ in range(200)]
    check = 0
    for call in range(10000):
        r = check * 7 + call
        hundredths = 99901 + r % 200000
        speed = min_speed_on_time(lists[r % 200], hundredths / 100.0)
        check = (check * 31 + speed + 1) % 1000000007
    print(f"10000 calls: checksum {check}")


main()
