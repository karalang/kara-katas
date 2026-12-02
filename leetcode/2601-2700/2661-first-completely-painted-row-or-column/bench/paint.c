// LeetCode #2661: First Completely Painted Row or Column -- the ★ arm in C,
// benched: each number's row and column looked up from where it sits, a
// count per row and per column, the same workload as paint.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

static int64_t *shuffled(int64_t *seed, int64_t k) {
    int64_t *p = malloc(sizeof(int64_t) * k);
    for (int64_t i = 0; i < k; i++) p[i] = i + 1;
    for (int64_t i = k - 1; i >= 1; i--) {
        int64_t j = place(seed, i + 1);
        int64_t t = p[i];
        p[i] = p[j];
        p[j] = t;
    }
    return p;
}

static int64_t first_complete_index(const int64_t *arr, int64_t len, int64_t **mat, int64_t m, int64_t n) {
    int64_t *wr = malloc(sizeof(int64_t) * (m * n + 1));
    int64_t *wc = malloc(sizeof(int64_t) * (m * n + 1));
    for (int64_t r = 0; r < m; r++)
        for (int64_t c = 0; c < n; c++) {
            wr[mat[r][c]] = r;
            wc[mat[r][c]] = c;
        }
    int64_t *rows = calloc(m, sizeof(int64_t));
    int64_t *cols = calloc(n, sizeof(int64_t));
    int64_t answer = -1;
    for (int64_t i = 0; i < len; i++) {
        int64_t r = wr[arr[i]], c = wc[arr[i]];
        rows[r]++;
        cols[c]++;
        if (rows[r] == n || cols[c] == m) {
            answer = i;
            break;
        }
    }
    free(wr);
    free(wc);
    free(rows);
    free(cols);
    return answer;
}

int main(void) {
    int64_t side = 500, cells = side * side;
    int64_t seed = 2661;
    int64_t *flat = shuffled(&seed, cells);
    int64_t **mat = malloc(sizeof(int64_t *) * side);
    for (int64_t r = 0; r < side; r++) {
        mat[r] = malloc(sizeof(int64_t) * side);
        for (int64_t c = 0; c < side; c++) mat[r][c] = flat[r * side + c];
    }
    int64_t *arr = shuffled(&seed, cells);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 80; pass++) {
        for (int k = 0; k < 1000; k++) {
            int64_t i = place(&seed, cells);
            int64_t j = place(&seed, cells);
            int64_t t = arr[i];
            arr[i] = arr[j];
            arr[j] = t;
        }
        int64_t answer = first_complete_index(arr, cells, mat, side, side);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    printf("80 passes over a 500 by 500 grid: checksum %lld\n", (long long)check);
    for (int64_t r = 0; r < side; r++) free(mat[r]);
    free(mat);
    free(flat);
    free(arr);
    return 0;
}
