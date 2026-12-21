#!/usr/bin/env python3
# LeetCode #1428: Leftmost Column with at Least a One -- Python mirror
# of the star arm: staircase from the top-right corner.

def leftmost_column(matrix):
    if not matrix:
        return -1
    row = 0
    col = len(matrix[0]) - 1
    answer = -1
    while row < len(matrix) and col >= 0:
        if matrix[row][col] == 1:
            answer = col
            col -= 1
        else:
            row += 1
    return answer


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def drawn_matrix(rows, cols, seed):
    matrix = []
    for _ in range(rows):
        seed, r = next_random(seed)
        first_one = r % (cols + 1)
        matrix.append([1 if j >= first_one else 0 for j in range(cols)])
    return matrix, seed


def main():
    shown = [
        leftmost_column([[0, 0], [1, 1]]),
        leftmost_column([[0, 0], [0, 1]]),
        leftmost_column([[0, 0], [0, 0]]),
        leftmost_column([[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 1, 1]]),
        leftmost_column([[1]]),
        leftmost_column([[0]]),
    ]
    print(" ".join(map(str, shown)))
    seed = 1428
    big, seed = drawn_matrix(1000, 1000, seed)
    print(f"1000x1000 matrix: {leftmost_column(big)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        rows = 1 + r % 12
        seed, r = next_random(seed)
        cols = 1 + r % 12
        matrix, seed = drawn_matrix(rows, cols, seed)
        got = leftmost_column(matrix)
        total += got
        check = (check * 131 + got + 1) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
