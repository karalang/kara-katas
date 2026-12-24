# LeetCode #1393: Design Underground System -- Python mirror of the
# star arm: open trips in a dict by id, completed route totals in a
# dict by (from, to) pair. O(1) per op. Stations are small integer
# ids here, as in the Kara arms.


class UndergroundSystem:
    def __init__(self):
        self.open = {}
        self.routes = {}

    def check_in(self, id, station, t):
        self.open[id] = (station, t)

    def check_out(self, id, station, t):
        frm, start = self.open.pop(id)
        total, count = self.routes.get((frm, station), (0, 0))
        self.routes[(frm, station)] = (total + t - start, count + 1)

    def get_average_time(self, frm, to):
        total, count = self.routes[(frm, to)]
        return total / count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def scaled(avg):
    return int(avg * 1000.0 + 0.5)


def main():
    global seed
    sys = UndergroundSystem()
    sys.check_in(45, 1, 3)
    sys.check_in(32, 2, 8)
    sys.check_in(27, 1, 10)
    sys.check_out(45, 3, 15)
    sys.check_out(27, 3, 20)
    sys.check_out(32, 4, 22)
    a = scaled(sys.get_average_time(1, 3))
    b = scaled(sys.get_average_time(2, 4))
    sys.check_in(10, 1, 24)
    c = scaled(sys.get_average_time(1, 3))
    sys.check_out(10, 3, 38)
    d = scaled(sys.get_average_time(1, 3))
    print(f"{a} {b} {c} {d}")
    seed = 42
    big = UndergroundSystem()
    t = 0
    check = 0
    for i in range(100000):
        id = i % 1000
        frm = next_random() % 20 + 1
        to = next_random() % 20 + 1
        t += next_random() % 5 + 1
        big.check_in(id, frm, t)
        t += next_random() % 20 + 1
        big.check_out(id, to, t)
        if i % 100 == 99:
            check = (check * 131 + scaled(big.get_average_time(frm, to))) % 1000000007
    print(f"100000 trips: {check}")
    seed = 1393
    total_check = 0
    for _ in range(2000):
        sys = UndergroundSystem()
        t = 0
        check = 0
        for i in range(40):
            id = i % 7
            frm = next_random() % 5 + 1
            to = next_random() % 5 + 1
            t += next_random() % 5 + 1
            sys.check_in(id, frm, t)
            t += next_random() % 20 + 1
            sys.check_out(id, to, t)
            check = (check * 131 + scaled(sys.get_average_time(frm, to))) % 1000000007
        total_check = (total_check * 131 + check) % 1000000007
    print(f"2000 random cases: checksum {total_check}")


if __name__ == "__main__":
    main()
