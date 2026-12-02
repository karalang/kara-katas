// LeetCode #2679: Sum in a Matrix -- benchmark. The ★ arm's sum: a copy
// of each row sorted, and the largest of each column of the sorted rows
// added. The same workload as matrix.kara; qsort sorts the rows.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { M = 300, N = 500 };

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t matrix_sum(const int64_t *nums, int64_t *rows) {
    memcpy(rows, nums, sizeof(int64_t) * M * N);
    for (int r = 0; r < M; r++) {
        qsort(rows + r * N, N, sizeof(int64_t), cmp);
    }
    int64_t score = 0;
    for (int c = 0; c < N; c++) {
        int64_t largest = 0;
        for (int r = 0; r < M; r++) {
            if (rows[r * N + c] > largest) {
                largest = rows[r * N + c];
            }
        }
        score += largest;
    }
    return score;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 2679;
    int64_t *nums = malloc(sizeof(int64_t) * M * N);
    int64_t *rows = malloc(sizeof(int64_t) * M * N);
    for (int i = 0; i < M * N; i++) {
        nums[i] = next_random(&seed) % 1001;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 150; pass++) {
        for (int j = 0; j < 1000; j++) {
            int64_t r = next_random(&seed) % M;
            int64_t c = next_random(&seed) % N;
            nums[r * N + c] = next_random(&seed) % 1001;
        }
        check = (check * 1009 + matrix_sum(nums, rows) + pass) % 1000000007;
    }
    printf("150 passes over a 300 by 500 matrix: checksum %lld\n", (long long)check);
    free(nums);
    free(rows);
    return 0;
}
