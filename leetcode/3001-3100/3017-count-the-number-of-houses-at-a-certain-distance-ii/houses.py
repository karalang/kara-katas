# LeetCode #3017 -- the ★ arm's mirror: the street as a cycle of the
# houses x to y with a tail off each end, and from each house a few runs
# of distances added at once to a difference array.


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


def show(v):
    return "[" + ", ".join(str(c) for c in v) + "]"


def main():
    first = count_of_pairs(3, 1, 3)
    second = count_of_pairs(5, 2, 4)
    third = count_of_pairs(4, 1, 1)
    print(f"{show(first)} {show(second)} {show(third)}")
    ring = count_of_pairs(100000, 1, 100000)
    line = count_of_pairs(100000, 50000, 50000)
    print(f"{show(ring[:3])} {show(ring[49998:50001])} {sum(ring)}")
    print(f"{show(line[:3])} {show(line[99997:])} {sum(line)}")
    seed = 3017
    pairs = 0
    check = 0

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    for _ in range(2000):
        n = 2 + nr() % 199
        x = 1 + nr() % n
        y = 1 + nr() % n
        for count in count_of_pairs(n, x, y):
            pairs += count
            check = (check * 31 + count) % 1000000007
    print(f"2000 random streets: {pairs} pairs, checksum {check}")


main()
