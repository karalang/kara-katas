// LeetCode #1428 bench -- C: the star arm (staircase) on 20 rounds of
// a 500x500 sorted binary matrix, LCG-drawn row thresholds.
#include <stdio.h>

static int matrix[500][500];

int main(void) {
    long long seed = 1428;
    long long check = 0;
    for (int round = 0; round < 20; round++) {
        for (int i = 0; i < 500; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            long long first_one = (seed / 65536) % 501;
            for (int j = 0; j < 500; j++) {
                matrix[i][j] = j >= first_one ? 1 : 0;
            }
        }
        int row = 0;
        int col = 499;
        int answer = -1;
        while (row < 500 && col >= 0) {
            if (matrix[row][col] == 1) {
                answer = col;
                col--;
            } else {
                row++;
            }
        }
        check = (check * 131 + answer + 1) % 1000000007;
    }
    printf("20 rounds of 500x500 matrix: checksum %lld\n", check);
    return 0;
}
