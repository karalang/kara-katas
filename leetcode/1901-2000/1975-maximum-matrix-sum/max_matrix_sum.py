# LeetCode #1975: Maximum Matrix Sum -- the ★ arm in Python


def max_matrix_sum(matrix):
    total = 0
    negatives = 0
    smallest = 1 << 63
    for row in matrix:
        for x in row:
            total += abs(x)
            if x < 0:
                negatives += 1
            smallest = min(smallest, abs(x))
    return total if negatives % 2 == 0 else total - 2 * smallest


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_matrix(n, limit):
    m = []
    for _ in range(n):
        row = []
        for _ in range(n):
            a = next_random()
            b = next_random()
            row.append((a * 32768 + b) % (2 * limit + 1) - limit)
        m.append(row)
    return m


def main():
    global seed
    print(f"{max_matrix_sum([[1, -1], [-1, 1]])} {max_matrix_sum([[1, 2, 3], [-1, -2, -3], [1, 2, 3]])}")
    edges = [
        max_matrix_sum([[-1, -2], [-3, -4]]),
        max_matrix_sum([[-1, -2], [-3, 4]]),
        max_matrix_sum([[-1, -2], [-3, 0]]),
        max_matrix_sum([[5, -1], [7, 9]]),
    ]
    print(" ".join(str(e) for e in edges))
    seed = 1975
    low = [[-100000] * 250 for _ in range(250)]
    random = random_matrix(250, 100000)
    flipped = [row[:] for row in random]
    flipped[0][0] = -flipped[0][0] - 1
    print(f"the most: {max_matrix_sum(low)} {max_matrix_sum(random)} {max_matrix_sum(flipped)}")
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 5
        m = random_matrix(n, 9)
        check = (check * 31 + max_matrix_sum(m) + 1000) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
