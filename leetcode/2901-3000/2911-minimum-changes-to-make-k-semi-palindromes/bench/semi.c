// LeetCode #2911: Minimum Changes to Make K Semi-palindromes -- the
// bench's C mirror (see semi.kara).
#include <stdint.h>
#include <stdio.h>

#define NONE 1000000000

static int64_t seed = 2911;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

enum { N = 200 };
static int64_t cost[N + 1][N + 1], best[N + 1][N / 2 + 1];

static int64_t minimum_changes(const char *b, int64_t n, int64_t k) {
    for (int64_t i = 0; i <= n; i++)
        for (int64_t j = 0; j <= n; j++) cost[i][j] = NONE;
    for (int64_t i = 0; i < n; i++)
        for (int64_t j = i + 2; j <= n; j++) {
            int64_t len = j - i;
            for (int64_t d = 1; d < len; d++) {
                if (len % d != 0) continue;
                int64_t changes = 0;
                for (int64_t r = 0; r < d; r++)
                    for (int64_t lo = i + r, hi = j - d + r; lo < hi; lo += d, hi -= d)
                        if (b[lo] != b[hi]) changes++;
                if (changes < cost[i][j]) cost[i][j] = changes;
            }
        }
    for (int64_t j = 0; j <= n; j++)
        for (int64_t p = 0; p <= k; p++) best[j][p] = NONE;
    best[0][0] = 0;
    for (int64_t j = 2; j <= n; j++)
        for (int64_t p = 1; p <= k; p++)
            for (int64_t i = 2 * (p - 1); i < j - 1; i++)
                if (best[i][p - 1] < NONE && best[i][p - 1] + cost[i][j] < best[j][p]) best[j][p] = best[i][p - 1] + cost[i][j];
    return best[n][k];
}

int main(void) {
    enum { COUNT = 30, ROUNDS = 2 };
    static char strings[COUNT][N + 1];
    int64_t ks[COUNT];
    for (int c = 0; c < COUNT; c++) {
        int64_t letters = 1 + next_random() % 26;
        for (int i = 0; i < N; i++) strings[c][i] = (char)(97 + next_random() % letters);
        ks[c] = 1 + next_random() % (N / 2);
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t changes = minimum_changes(strings[c], N, ks[c]);
            total += changes;
            check = (check * 31 + changes + round) % 1000000007;
        }
    printf("%d strings of %d, %d rounds: changes total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    return 0;
}
