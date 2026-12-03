# LeetCode #3296 -- Python mirror of seconds.kara: within T seconds a
# worker with time t lowers the mountain by (isqrt(8 T / t + 1) - 1) / 2,
# and the fewest seconds is the smallest T whose total reaches the
# height, by binary search on T.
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


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [(4, [2, 1, 1]), (10, [3, 2, 2, 4]), (5, [1]), (1, [5]), (100000, [1000000])]
    print(show([min_number_of_seconds(h, times) for h, times in examples]))
    seed = 3296
    big = []
    for top in [1000000, 10]:
        times = []
        for _ in range(10000):
            high = next_random()
            low = next_random()
            times.append(1 + (high * 32768 + low) % top)
        big.append(min_number_of_seconds(100000, times))
    big.append(min_number_of_seconds(100000, [1] * 10000))
    print(show(big))
    total = 0
    check = 0
    for _ in range(3000):
        height = 1 + next_random() % 40
        n = 1 + next_random() % 6
        times = [1 + next_random() % 12 for _ in range(n)]
        seconds = min_number_of_seconds(height, times)
        total += seconds
        check = (check * 31 + seconds) % 1000000007
    print(f"3000 random cases: second sum {total}, checksum {check}")


main()
