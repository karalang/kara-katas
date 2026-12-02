# LeetCode #3017: Count the Number of Houses at a Certain Distance II --
# the bench twin of houses.kara: the street as a cycle of the houses x to
# y with a tail off each end, and from each house a few runs of distances
# added at once to a difference array.


def add(diff, lo, hi, times):
    if lo <= hi:
        diff[lo] += times
        diff[hi + 1] -= times


def cycle_from(diff, p, l):
    if p > 0:
        add(diff, p, p, 1)
    add(diff, p + 1, p + (l - 1) // 2, 2)
    if l % 2 == 0:
        add(diff, p + l // 2, p + l // 2, 1)


def count_of_pairs(n, x, y):
    x, y = min(x, y), max(x, y)
    l = y - x + 1
    a, b = x - 1, n - y
    chord = min(y - x, 1)
    diff = [0] * (n + 2)
    for i in range(1, n + 1):
        if i < x:
            p = x - i
            add(diff, 1, i - 1, 1)
            add(diff, 1, p - 1, 1)
            cycle_from(diff, p, l)
            add(diff, p + chord + 1, p + chord + b, 1)
        elif i > y:
            p = i - y
            add(diff, 1, n - i, 1)
            add(diff, 1, p - 1, 1)
            cycle_from(diff, p, l)
            add(diff, p + chord + 1, p + chord + a, 1)
        else:
            cycle_from(diff, 0, l)
            to_x = min(i - x, l - (i - x))
            to_y = min(y - i, l - (y - i))
            add(diff, to_x + 1, to_x + a, 1)
            add(diff, to_y + 1, to_y + b, 1)
    result = [0] * n
    run = 0
    for k in range(1, n + 1):
        run += diff[k]
        result[k - 1] = run
    return result


def main():
    count, n, rounds = 20, 100000, 3
    seed = 3017
    streets = []
    for _ in range(count):
        seed = (seed * 1103515245 + 12345) % 2147483648
        x = 1 + (seed // 65536) % n
        seed = (seed * 1103515245 + 12345) % 2147483648
        y = 1 + (seed // 65536) % n
        streets.append((x, y))
    check = 0
    for rnd in range(rounds):
        for x, y in streets:
            for c in count_of_pairs(n, x, y):
                check = (check * 31 + c + rnd) % 1000000007
    print(f"{count} streets of {n} houses, {rounds} rounds: checksum {check}")


main()
