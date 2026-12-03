# LeetCode #3296 -- the bench, in Python, the same as seconds.kara:
# within T seconds a worker with time t lowers the mountain by
# (isqrt(8 T / t + 1) - 1) / 2, and the fewest seconds is the smallest T
# whose total reaches the height, by binary search on T.
from math import isqrt


def min_number_of_seconds(mountain_height, worker_times):
    fastest = min(worker_times)
    low = 1
    high = fastest * mountain_height * (mountain_height + 1) // 2
    while low < high:
        middle = low + (high - low) // 2
        lowered = 0
        for t in worker_times:
            lowered += (isqrt(8 * (middle // t) + 1) - 1) // 2
            if lowered >= mountain_height:
                break
        if lowered >= mountain_height:
            high = middle
        else:
            low = middle + 1
    return low


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    # 140 cases of a mountain of 100000 and 10000 workers, the
    # constraints' most, with times up to 10^6, all drawn before any is
    # answered
    seed = 3296
    cases = []
    for _ in range(140):
        times = []
        for _ in range(10000):
            high = next_random()
            low = next_random()
            times.append(1 + (high * 32768 + low) % 1000000)
        cases.append(times)
    total = 0
    check = 0
    for times in cases:
        seconds = min_number_of_seconds(100000, times)
        total += seconds
        check = (check * 31 + seconds) % 1000000007
    print(f"140 cases of 10000 workers: second sum {total}, checksum {check}")


main()
