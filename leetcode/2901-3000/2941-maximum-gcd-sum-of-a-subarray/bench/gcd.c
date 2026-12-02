// LeetCode #2941 bench -- mirror of gcd.kara: for each end, the runs of
// starts sharing a gcd, each with its earliest start.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t gcd(int64_t a, int64_t b) { return b == 0 ? a : gcd(b, a % b); }

static int64_t before[N + 1];
static int64_t run_g[2][64], run_s[2][64];

static int64_t max_gcd_sum(const int64_t *nums, int64_t n, int64_t k) {
    before[0] = 0;
    for (int64_t i = 0; i < n; i++) before[i + 1] = before[i] + nums[i];
    int64_t best = 0;
    int cur = 0, len = 0;
    for (int64_t r = 0; r < n; r++) {
        int nx = 1 - cur, nlen = 0;
        for (int t = 0; t < len; t++) {
            int64_t h = gcd(run_g[cur][t], nums[r]);
            if (nlen > 0 && run_g[nx][nlen - 1] == h) continue;
            run_g[nx][nlen] = h;
            run_s[nx][nlen] = run_s[cur][t];
            nlen++;
        }
        if (nlen == 0 || run_g[nx][nlen - 1] != nums[r]) {
            run_g[nx][nlen] = nums[r];
            run_s[nx][nlen] = r;
            nlen++;
        }
        cur = nx;
        len = nlen;
        for (int t = 0; t < len; t++) {
            int64_t start = run_s[cur][t];
            if (r - start + 1 >= k) {
                int64_t v = (before[r + 1] - before[start]) * run_g[cur][t];
                if (v > best) best = v;
            }
        }
    }
    return best;
}

static int64_t seed = 2941;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int count = 20, rounds = 4;
    int64_t *nums = malloc(sizeof(int64_t) * count * N);
    int64_t *ks = malloc(sizeof(int64_t) * count);
    const int64_t bases[4] = {1, 2, 6, 12};
    for (int c = 0; c < count; c++) {
        for (int i = 0; i < N; i++) nums[(int64_t)c * N + i] = bases[c % 4] * (1 + next_random() % 30000);
        ks[c] = 1 + next_random() % 1000;
    }
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + max_gcd_sum(nums + (int64_t)c * N, N, ks[c]) % 1000000007 + round) % 1000000007;
    printf("%d arrays of 100000, %d rounds: checksum %lld\n", count, rounds, (long long)check);
    free(nums);
    free(ks);
    return 0;
}
