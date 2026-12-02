// LeetCode #3149 -- the ★ arm in C: a table over (the set placed, the
// last placed), filled from the full set down, holds the least cost of
// finishing the cycle back to 0; the answer is read off from 0, each
// time taking the smallest next value that keeps the least.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t iabs(int64_t v) { return v < 0 ? -v : v; }

static void find_permutation(const int64_t *nums, int n, int64_t *perm) {
    int64_t full = ((int64_t)1 << n) - 1;
    int64_t none = INT64_MAX;
    int64_t *finish = malloc(sizeof(int64_t) * ((size_t)1 << n) * n);
    for (int64_t i = 0; i < ((int64_t)1 << n) * n; i++) finish[i] = none;
    for (int last = 0; last < n; last++) finish[full * n + last] = iabs(last - nums[0]);
    for (int64_t mask = full - 1; mask >= 1; mask--) {
        if ((mask & 1) == 0) continue;
        for (int last = 0; last < n; last++) {
            if (((mask >> last) & 1) == 0) continue;
            int64_t least = none;
            for (int next = 0; next < n; next++) {
                if (((mask >> next) & 1) == 0) {
                    int64_t c = iabs(last - nums[next]) + finish[(mask | ((int64_t)1 << next)) * n + next];
                    if (c < least) least = c;
                }
            }
            finish[mask * n + last] = least;
        }
    }
    int len = 0;
    perm[len++] = 0;
    int64_t mask = 1;
    int last = 0;
    while (mask != full) {
        for (int next = 0; next < n; next++) {
            if (((mask >> next) & 1) == 0 &&
                iabs(last - nums[next]) + finish[(mask | ((int64_t)1 << next)) * n + next] == finish[mask * n + last]) {
                perm[len++] = next;
                mask |= (int64_t)1 << next;
                last = next;
                break;
            }
        }
    }
    free(finish);
}

static int64_t seed = 3149;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void shuffled(int n, int64_t *out) {
    for (int i = 0; i < n; i++) out[i] = i;
    int i = n;
    while (i > 1) {
        int j = (int)(next_random() % i);
        i--;
        int64_t t = out[i];
        out[i] = out[j];
        out[j] = t;
    }
}

int main(void) {
    static int64_t cases[40][14];
    for (int c = 0; c < 40; c++) shuffled(14, cases[c]);
    int64_t check = 0, perm[14];
    for (int c = 0; c < 40; c++) {
        find_permutation(cases[c], 14, perm);
        for (int i = 0; i < 14; i++) check = (check * 31 + perm[i]) % 1000000007;
    }
    printf("40 permutations of 14: checksum %lld\n", (long long)check);
    return 0;
}
