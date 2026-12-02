# LeetCode #3000: Maximum Area of Longest Diagonal Rectangle -- the
# bench: 20000 lists of 100 rectangles with sides up to 100, LeetCode's
# most, answered 50 times by ★.


def area_of_max_diagonal(dimensions):
    best_diagonal = 0
    best_area = 0
    for d in dimensions:
        diagonal = d[0] * d[0] + d[1] * d[1]
        area = d[0] * d[1]
        if diagonal > best_diagonal or (diagonal == best_diagonal and area > best_area):
            best_diagonal = diagonal
            best_area = area
    return best_area


SEED = [3000]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 20000, 50
    cases = []
    for _ in range(count):
        dimensions = []
        for _ in range(100):
            a = 1 + next_random() % 100
            b = 1 + next_random() % 100
            dimensions.append([a, b])
        cases.append(dimensions)
    check = 0
    for rnd in range(rounds):
        for dimensions in cases:
            check = (check * 31 + area_of_max_diagonal(dimensions) + rnd) % 1000000007
    print(f"{count} lists of 100 rectangles, {rounds} rounds: checksum {check}")


main()
