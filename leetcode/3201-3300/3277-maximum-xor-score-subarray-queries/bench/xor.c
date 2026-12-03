// LeetCode #3277 -- the bench, in C, the same as xor.kara:
// score[i][j] = score[i][j-1] ^ score[i+1][j], best[i][j] the largest of
// score[i][j], best[i][j-1] and best[i+1][j]; each query one lookup.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }

static int64_t *maximum_subarray_xor(const int64_t *nums, int n, const int64_t (*queries)[2], int q) {
    int64_t **score = malloc(sizeof(int64_t *) * n);
    int64_t **best = malloc(sizeof(int64_t *) * n);
    for (int i = 0; i < n; i++) {
        score[i] = calloc(n, sizeof(int64_t));
        best[i] = calloc(n, sizeof(int64_t));
    }
    for (int i = n - 1; i >= 0; i--) {
        score[i][i] = nums[i];
        best[i][i] = nums[i];
        for (int j = i + 1; j < n; j++) {
            score[i][j] = score[i][j - 1] ^ score[i + 1][j];
            best[i][j] = max64(score[i][j], max64(best[i][j - 1], best[i + 1][j]));
        }
    }
    int64_t *answers = malloc(sizeof(int64_t) * q);
    for (int k = 0; k < q; k++) answers[k] = best[queries[k][0]][queries[k][1]];
    for (int i = 0; i < n; i++) {
        free(score[i]);
        free(best[i]);
    }
    free(score);
    free(best);
    return answers;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 4 arrays of 2000 values below 2^31, the constraints' most, each
    // with 100000 random queries, all drawn before any is answered
    int64_t seed = 3277;
    static int64_t arrays[4][2000];
    static int64_t asked[4][100000][2];
    for (int r = 0; r < 4; r++) {
        for (int i = 0; i < 2000; i++) {
            int64_t hi = next_random(&seed);
            arrays[r][i] = hi * 65536 + next_random(&seed);
        }
        for (int k = 0; k < 100000; k++) {
            int64_t a = next_random(&seed) % 2000;
            int64_t b = next_random(&seed) % 2000;
            asked[r][k][0] = a < b ? a : b;
            asked[r][k][1] = a < b ? b : a;
        }
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 4; r++) {
        int64_t *answers = maximum_subarray_xor(arrays[r], 2000, (const int64_t (*)[2])asked[r], 100000);
        for (int k = 0; k < 100000; k++) {
            total += answers[k];
            check = (check * 31 + answers[k]) % 1000000007;
        }
        free(answers);
    }
    printf("4 arrays of 2000 values, 100000 queries each: answer sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
