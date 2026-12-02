// LeetCode #3135 -- the ★ arm in C: n + m - 2 L, L the longest common
// substring from the run DP, one row walked right to left.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t min_operations(const char *a, int64_t n, const char *b, int64_t m) {
    int64_t *run = calloc(m + 1, sizeof(int64_t));
    int64_t longest = 0;
    for (int64_t i = 1; i <= n; i++) {
        for (int64_t j = m; j >= 1; j--) {
            run[j] = a[i - 1] == b[j - 1] ? run[j - 1] + 1 : 0;
            if (run[j] > longest) longest = run[j];
        }
    }
    free(run);
    return n + m - 2 * longest;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static void word(char *out, int64_t n, int64_t letters, int64_t *seed) {
    for (int64_t i = 0; i < n; i++) out[i] = (char)(97 + next_random(seed) % letters);
}

int main(void) {
    int64_t seed = 3135;
    static char initial[10][1000], target[10][1000];
    for (int p = 0; p < 10; p++) {
        int64_t letters = 2 + 2 * p;
        word(initial[p], 1000, letters, &seed);
        word(target[p], 1000, letters, &seed);
    }
    int64_t check = 0;
    for (int r = 0; r < 5; r++)
        for (int p = 0; p < 10; p++)
            check = (check * 31 + min_operations(initial[p], 1000, target[p], 1000)) % 1000000007;
    printf("10 pairs of 1000 letters, 5 rounds: checksum %lld\n", (long long)check);
    return 0;
}
