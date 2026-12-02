// LeetCode #1931: Painting a Grid With Three Different Colors -- bench: the
// ★ arm, 480 calls of 4 or 5 rows and 500 to 1000 columns

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007

static int64_t color_the_grid(int64_t m, int64_t n) {
    int64_t total = 1;
    for (int64_t i = 0; i < m; i++) total *= 3;
    int64_t (*cols)[5] = malloc(sizeof(int64_t[5]) * (size_t)total);
    int64_t k = 0;
    for (int64_t code = 0; code < total; code++) {
        int64_t rest = code, ok = 1;
        for (int64_t r = 0; r < m; r++) {
            cols[k][r] = rest % 3;
            rest /= 3;
            if (r > 0 && cols[k][r] == cols[k][r - 1]) ok = 0;
        }
        if (ok) k++;
    }
    char *fits = malloc((size_t)(k * k));
    for (int64_t a = 0; a < k; a++)
        for (int64_t b = 0; b < k; b++) {
            int ok = 1;
            for (int64_t r = 0; r < m; r++)
                if (cols[a][r] == cols[b][r]) ok = 0;
            fits[a * k + b] = (char)ok;
        }
    int64_t *ways = malloc(sizeof(int64_t) * (size_t)k);
    for (int64_t a = 0; a < k; a++) ways[a] = 1;
    for (int64_t c = 1; c < n; c++) {
        int64_t *next = calloc((size_t)k, sizeof(int64_t));
        for (int64_t a = 0; a < k; a++)
            for (int64_t b = 0; b < k; b++)
                if (fits[a * k + b]) next[b] = (next[b] + ways[a]) % MOD;
        free(ways);
        ways = next;
    }
    int64_t sum = 0;
    for (int64_t a = 0; a < k; a++) sum = (sum + ways[a]) % MOD;
    free(ways);
    free(fits);
    free(cols);
    return sum;
}

int main(void) {
    int64_t check = 0;
    for (int64_t i = 0; i < 480; i++) {
        int64_t m = 4 + (check + i) % 2;
        int64_t n = 500 + (check + 7 * i) % 501;
        check = (check * 31 + color_the_grid(m, n)) % 1000000007;
    }
    printf("480 calls: checksum %lld\n", (long long)check);
    return 0;
}
