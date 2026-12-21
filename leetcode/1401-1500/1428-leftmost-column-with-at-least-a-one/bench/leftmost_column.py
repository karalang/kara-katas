#!/usr/bin/env python3
# LeetCode #1428 bench -- Python: the star arm (staircase) on 20 rounds
# of a 500x500 sorted binary matrix, LCG-drawn row thresholds.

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


def main():
    seed = 1428
    check = 0
    for _ in range(20):
        matrix = []
        for _ in range(500):
            seed = (seed * 1103515245 + 12345) % 2147483648
            first_one = (seed // 65536) % 501
            matrix.append([1 if j >= first_one else 0 for j in range(500)])
        check = (check * 131 + leftmost_column(matrix) + 1) % 1000000007
    print(f"20 rounds of 500x500 matrix: checksum {check}")


if __name__ == "__main__":
    main()
