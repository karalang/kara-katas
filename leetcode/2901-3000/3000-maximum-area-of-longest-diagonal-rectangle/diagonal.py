# LeetCode #3000: Maximum Area of Longest Diagonal Rectangle -- the
# mirror of diagonal.kara: the diagonals compared squared, the area
# breaking a tie, in one pass.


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


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    print(f"{area_of_max_diagonal([[9, 3], [8, 6]])} {area_of_max_diagonal([[3, 4], [4, 3]])}")
    square = [[100, 100] for _ in range(100)]
    print(f"{area_of_max_diagonal(square)} {area_of_max_diagonal([[1, 7], [5, 5]])}")
    SEED[0] = 3000
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 100
        side = [10, 100][next_random() % 2]
        dimensions = []
        for _ in range(n):
            a = 1 + next_random() % side
            b = 1 + next_random() % side
            dimensions.append([a, b])
        area = area_of_max_diagonal(dimensions)
        total += area
        check = (check * 31 + area) % 1000000007
    print(f"20000 random lists: areas {total}, checksum {check}")


main()
