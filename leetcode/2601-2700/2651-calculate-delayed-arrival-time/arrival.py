# LeetCode #2651: Calculate Delayed Arrival Time -- Python mirror of the
# ★ arm: the hours added, and the day's 24 taken off by a remainder.


def find_delayed_arrival_time(arrival, delayed):
    return (arrival + delayed) % 24


class Rng:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    for arrival, delayed in [(15, 5), (13, 11), (23, 1), (7, 24), (23, 24), (1, 1)]:
        print(f"{arrival} + {delayed} -> {find_delayed_arrival_time(arrival, delayed)}")
    total = check = 0
    for arrival in range(1, 24):
        for delayed in range(1, 25):
            a = find_delayed_arrival_time(arrival, delayed)
            total += a
            check = (check * 31 + a) % 1000000007
    print(f"all 552 pairs: total {total}, checksum {check}")
    rng = Rng(2651)
    total = check = 0
    for _ in range(2000):
        arrival = rng.next() % 23 + 1
        delayed = rng.next() % 24 + 1
        a = find_delayed_arrival_time(arrival, delayed)
        total += a
        check = (check * 31 + a) % 1000000007
    print(f"2000 random pairs: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
