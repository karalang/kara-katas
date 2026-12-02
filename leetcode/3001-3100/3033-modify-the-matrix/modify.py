# LeetCode #3033: Modify the Matrix -- the Python mirror of modify.kara:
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


def fold_grid(grid, check):
    total = 0
    for row in grid:
        for v in row:
            total += v
            check = (check * 31 + v) % 1000000007
    return total, check


def main():
    print(modified_matrix([[1, 2, -1], [4, -1, 6], [7, 8, 9]]))
    print(modified_matrix([[3, -1], [5, 2]]))
    sparse = [[j * 2 if (i * 7 + j) % 50 == 0 else -1 for j in range(50)] for i in range(50)]
    big, check = fold_grid(modified_matrix(sparse), 0)
    print(f"{big} {check}")
    seed = 3033

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        top = [4, 21, 101][nr() % 3]
        holes = [1, 3, 8][nr() % 3]
        m = 2 + nr() % 49
        n = 2 + nr() % 49
        matrix = []
        for _ in range(m):
            row = []
            for _ in range(n):
                row.append(-1 if nr() % holes == 0 else nr() % top)
            matrix.append(row)
        for j in range(n):
            keep = nr() % m
            if matrix[keep][j] == -1:
                matrix[keep][j] = nr() % top
        t, check = fold_grid(modified_matrix(matrix), check)
        total += t
    print(f"20000 random matrices: cells sum {total}, checksum {check}")


main()
