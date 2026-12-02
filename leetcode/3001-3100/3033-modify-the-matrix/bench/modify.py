# LeetCode #3033: Modify the Matrix -- the bench twin of modify.kara:
# each column's largest value found in one pass over the rows, then a
# copy of the matrix with every -1 replaced by its column's largest.


def modified_matrix(matrix):
    n = len(matrix[0])
    largest = [-1] * n
    for row in matrix:
        for j in range(n):
            largest[j] = max(largest[j], row[j])
    answer = [row[:] for row in matrix]
    for row in answer:
        for j in range(n):
            if row[j] == -1:
                row[j] = largest[j]
    return answer


def main():
    count, size, rounds = 2000, 50, 10
    seed = 3033

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        matrix = []
        for _ in range(size):
            row = []
            for _ in range(size):
                r = nr() % 404
                row.append(-1 if r < 101 else r % 101)
            matrix.append(row)
        cases.append(matrix)
    check = 0
    for rnd in range(rounds):
        for matrix in cases:
            answer = modified_matrix(matrix)
            total = 0
            for row in answer:
                for x in row:
                    total += x
            check = (check * 31 + total + rnd) % 1000000007
    print(f"{count} matrices of {size} by {size}, {rounds} rounds: checksum {check}")


main()
