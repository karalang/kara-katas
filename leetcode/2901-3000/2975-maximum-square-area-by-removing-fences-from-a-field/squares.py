# LeetCode #2975: Maximum Square Area by Removing Fences From a Field --
# the mirror of squares.kara: every horizontal gap in a set, every
# vertical gap looked up in it, the largest found squared.


def maximize_square_area(m, n, h_fences, v_fences):
    hs = list(h_fences) + [1, m]
    vs = list(v_fences) + [1, n]
    gaps = set()
    for i in range(len(hs)):
        for j in range(i + 1, len(hs)):
            gaps.add(abs(hs[i] - hs[j]))
    side = 0
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            gap = abs(vs[i] - vs[j])
            if gap > side and gap in gaps:
                side = gap
    if side == 0:
        return -1
    return side * side % 1000000007


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def fences(k, side):
    places = []
    if side > 2:
        for _ in range(k):
            wide = next_random() * 32768 + next_random()
            places.append(2 + wide % (side - 2))
    places = sorted(set(places))
    for i in range(len(places) - 1, 0, -1):
        j = next_random() % (i + 1)
        places[i], places[j] = places[j], places[i]
    return places


def main():
    print(f"{maximize_square_area(4, 3, [2, 3], [2])} {maximize_square_area(6, 7, [2], [4])}")
    SEED[0] = 2975
    h = fences(600, 1000000000)
    v = fences(600, 999999999)
    print(f"{len(h)} {len(v)} {maximize_square_area(1000000000, 999999999, h, v)}")
    total = 0
    none = 0
    check = 0
    for _ in range(20000):
        top = [12, 100, 1000000000][next_random() % 3]
        m = 3 + (next_random() * 32768 + next_random()) % (top - 2)
        n = 3 + (next_random() * 32768 + next_random()) % (top - 2)
        h = fences(1 + next_random() % 12, m)
        v = fences(1 + next_random() % 12, n)
        area = maximize_square_area(m, n, h, v)
        if area < 0:
            none += 1
        else:
            total = (total + area) % 1000000007
        check = (check * 31 + area + 1) % 1000000007
    print(f"20000 random fields: {none} with no square, areas {total}, checksum {check}")


main()
