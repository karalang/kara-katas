# LeetCode #1396: Design Underground System -- Python mirror of the ★
# arm: each passenger's check-in kept by id, and each route's total time
# and trip count kept by its pair of stations.


class UndergroundSystem:
    def __init__(self):
        self.inside = {}
        self.routes = {}

    def check_in(self, id, station_name, t):
        self.inside[id] = (station_name, t)

    def check_out(self, id, station_name, t):
        start, t0 = self.inside.pop(id)
        total, count = self.routes.get((start, station_name), (0, 0))
        self.routes[(start, station_name)] = (total + t - t0, count + 1)

    def get_average_time(self, start_station, end_station):
        total, count = self.routes[(start_station, end_station)]
        return total / count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


STATIONS = ["Leyton", "Paradise", "Cambridge", "Waterloo", "Bank", "Angel", "Oval", "Temple"]


# a run of `steps` operations among `riders` passengers and the first
# `stops` stations, every one valid: a passenger outside checks in, one
# inside checks out, and an average is asked only of a route travelled;
# returns the averages asked for
def ride(system, steps, riders, stops):
    inside = {}
    travelled = []
    t = 0
    asked = []
    for _ in range(steps):
        t += 1 + next_random() % 20
        kind = next_random() % 3
        if kind == 2 and travelled:
            start, end = travelled[next_random() % len(travelled)]
            asked.append(system.get_average_time(start, end))
            continue
        rider = next_random() % riders
        station = STATIONS[next_random() % stops]
        if rider in inside:
            system.check_out(rider, station, t)
            route = (inside.pop(rider), station)
            if route not in travelled:
                travelled.append(route)
        else:
            system.check_in(rider, station, t)
            inside[rider] = station
    return asked


def main():
    global seed
    a = UndergroundSystem()
    a.check_in(45, "Leyton", 3)
    a.check_in(32, "Paradise", 8)
    a.check_in(27, "Leyton", 10)
    a.check_out(45, "Waterloo", 15)
    a.check_out(27, "Waterloo", 20)
    a.check_out(32, "Cambridge", 22)
    first = [a.get_average_time("Paradise", "Cambridge"), a.get_average_time("Leyton", "Waterloo")]
    a.check_in(10, "Leyton", 24)
    first.append(a.get_average_time("Leyton", "Waterloo"))
    a.check_out(10, "Waterloo", 38)
    first.append(a.get_average_time("Leyton", "Waterloo"))
    b = UndergroundSystem()
    second = []
    for rider, start, end in [(10, 3, 8), (5, 10, 16), (2, 21, 30)]:
        b.check_in(rider, "Leyton", start)
        b.check_out(rider, "Paradise", end)
        second.append(b.get_average_time("Leyton", "Paradise"))
    print(" ".join(f"{x:.5f}" for x in first) + " / " + " ".join(f"{x:.5f}" for x in second))
    seed = 1396
    asked = ride(UndergroundSystem(), 20000, 1000, 8)
    check = 0
    for x in asked:
        check = (check * 131 + int(x * 100000)) % 1000000007
    print(f"20000 steps: {len(asked)} averages, checksum {check}, last {asked[-1]:.5f}")
    check = 0
    count = 0
    for c in range(2000):
        steps = 1 + next_random() % 60
        riders = 1 + next_random() % 6
        stops = 1 + next_random() % 4
        for x in ride(UndergroundSystem(), steps, riders, stops):
            count += 1
            check = (check * 131 + int(x * 100000)) % 1000000007
    print(f"2000 random runs: {count} averages, checksum {check}")


main()
