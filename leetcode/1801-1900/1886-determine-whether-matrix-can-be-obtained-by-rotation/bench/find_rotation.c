// LeetCode #1886: Determine Whether Matrix Can Be Obtained By Rotation -- the
// bench in C: the same ★ algorithm and workload as find_rotation.kara.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

#define N 10
#define CASES 1000

static int64_t mats[CASES][N][N];
static int64_t targets[CASES][N][N];

static bool find_rotation(int64_t mat[N][N], int64_t target[N][N], int n) {
    bool turns[4] = {true, true, true, true};
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            int64_t v = mat[i][j];
            if (target[i][j] != v) turns[0] = false;
            if (target[j][n - 1 - i] != v) turns[1] = false;
            if (target[n - 1 - i][n - 1 - j] != v) turns[2] = false;
            if (target[n - 1 - j][i] != v) turns[3] = false;
        }
    }
    return turns[0] || turns[1] || turns[2] || turns[3];
}

static int64_t seed = 1886;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    int n = N;
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) mats[c][i][j] = next_random() % 2;
        int64_t t[N][N], r[N][N];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) t[i][j] = mats[c][i][j];
        int64_t k = next_random() % 4;
        for (int64_t q = 0; q < k; q++) {
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++) r[j][n - 1 - i] = t[i][j];
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++) t[i][j] = r[i][j];
        }
        if (next_random() % 2 == 0) {
            int64_t cell = next_random() % (n * n);
            t[cell / n][cell % n] = 1 - t[cell / n][cell % n];
        }
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) targets[c][i][j] = t[i][j];
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 1000000; call++) {
        int64_t c = (check * 7 + call) % CASES;
        check = (check * 31 + (find_rotation(mats[c], targets[c], n) ? 2 : 1)) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
