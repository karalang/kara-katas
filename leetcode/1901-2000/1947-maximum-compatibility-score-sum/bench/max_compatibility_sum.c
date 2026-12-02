// LeetCode #1947 bench: ten surveys of 8 students, 8 mentors and 8
// questions built once, then 50000 calls of the ★ arm, each on the survey
// the checksum so far picks.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define M 8
#define Q 8

// every pair's score counted once; then best[mask] is the most the first
// popcount(mask) students can score with the mentors in mask
static int64_t max_compatibility_sum(int64_t s[M][Q], int64_t t[M][Q], int m, int n) {
    int64_t score[M][M] = {{0}};
    for (int i = 0; i < m; i++)
        for (int j = 0; j < m; j++)
            for (int k = 0; k < n; k++)
                if (s[i][k] == t[j][k]) score[i][j]++;
    int full = 1 << m;
    int64_t *best = calloc(full, sizeof(int64_t));
    for (int mask = 0; mask < full; mask++) {
        int i = __builtin_popcount(mask);
        if (i == m) continue;
        for (int j = 0; j < m; j++) {
            if ((mask & (1 << j)) == 0) {
                int next = mask | (1 << j);
                int64_t v = best[mask] + score[i][j];
                if (v > best[next]) best[next] = v;
            }
        }
    }
    int64_t r = best[full - 1];
    free(best);
    return r;
}

static int64_t seed = 1947;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t students[10][M][Q], mentors[10][M][Q];
    for (int c = 0; c < 10; c++) {
        for (int i = 0; i < M; i++)
            for (int k = 0; k < Q; k++) students[c][i][k] = next_random() % 2;
        for (int i = 0; i < M; i++)
            for (int k = 0; k < Q; k++) mentors[c][i][k] = next_random() % 2;
    }
    int64_t check = 0;
    for (int c = 0; c < 50000; c++) {
        int k = (int)(check % 10);
        check = (check * 31 + max_compatibility_sum(students[k], mentors[k], M, Q) + 1) % 1000000007;
    }
    printf("50000 calls: checksum %lld\n", (long long)check);
    return 0;
}
