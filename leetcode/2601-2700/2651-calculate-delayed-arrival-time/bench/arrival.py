# LeetCode #2651: Calculate Delayed Arrival Time -- the ★ arm in Python,
# benched: the hours added and the day's 24 taken off by a remainder,
# asked of every flight in a board, and the same workload as
# arrival.kara.

seed = 2651


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def find_delayed_arrival_time(arrival, delayed):
    return (arrival + delayed) % 24


def main():
    n = 1000000
    arrivals = []
    delays = []
    for _ in range(n):
        arrivals.append(next_random() % 23 + 1)
        delays.append(next_random() % 24 + 1)
    check = 0
    for p in range(200):
        for _ in range(100):
            hi = next_random()
            i = (hi * 32768 + next_random()) % n
            delays[i] = next_random() % 24 + 1
        total = 0
        for i in range(n):
            total += find_delayed_arrival_time(arrivals[i], delays[i])
        check = (check * 1009 + total + p) % 1000000007
    print(f"200 passes over 1000000 flights: checksum {check}")


main()
