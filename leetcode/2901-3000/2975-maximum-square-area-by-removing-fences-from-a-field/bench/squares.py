# LeetCode #2975: Maximum Square Area by Removing Fences From a Field --
# the bench mirror of squares.kara: every horizontal gap in a set, every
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
    count, rounds = 50, 3
    m, n = 1000000000, 999999999
    SEED[0] = 2975
    cases = []
    for _ in range(count):
        h = fences(600, m)
        v = fences(600, n)
        cases.append((h, v))
    check = 0
    for rnd in range(rounds):
        for h, v in cases:
            check = (check * 31 + maximize_square_area(m, n, h, v) + rnd) % 1000000007
    print(f"{count} fields with 600 fences each way, {rounds} rounds: checksum {check}")


main()
