# LeetCode #1396 bench -- Python: each passenger's check-in kept by id,
# each route's total and count kept by its pair of station names.


class UndergroundSystem:
    def __init__(self):
        self.inside = {}
        self.routes = {}

    def check_in(self, id, station_name, t):
        self.inside[id] = (station_name, t)

    def check_out(self, id, station_name, t):
        start, t0 = self.inside.pop(id)
        route = (start, station_name)
        total, count = self.routes.get(route, (0, 0))
        self.routes[route] = (total + (t - t0), count + 1)

    def get_average_time(self, start_station, end_station):
        total, count = self.routes[(start_station, end_station)]
        return total / count


def main():
    stations = ["Leyton", "Paradise", "Cambridge", "Waterloo", "Bank", "Angel", "Oval", "Temple"]
    seed = 1396

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    system = UndergroundSystem()
    inside = [-1] * 1000
    seen = [False] * 64
    routes = []
    t = 0
    asked = 0
    check = 0
    for _ in range(3000000):
        t += 1 + next_random() % 20
        if next_random() % 3 == 2 and routes:
            r = routes[next_random() % len(routes)]
            average = system.get_average_time(stations[r // 8], stations[r % 8])
            check = (check * 131 + int(average * 100000.0)) % 1000000007
            asked += 1
            continue
        rider = next_random() % 1000
        s = next_random() % 8
        if inside[rider] >= 0:
            system.check_out(rider, stations[s], t)
            r = inside[rider] * 8 + s
            if not seen[r]:
                seen[r] = True
                routes.append(r)
            inside[rider] = -1
        else:
            system.check_in(rider, stations[s], t)
            inside[rider] = s
    print(f"3 * 10^6 operations: {asked} averages, checksum {check}")


main()
