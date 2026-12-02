// LeetCode #1906: Minimum Absolute Difference Queries --
// the bench in C: the ★ arm over 20 calls, as min_difference.kara. Each
// call allocates its own table of counts and its answers.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t *min_difference(const int64_t *nums, long n, int64_t (*queries)[2], long q) {
    int64_t (*before)[101] = malloc(sizeof(int64_t[101]) * (size_t)(n + 1));
    memset(before[0], 0, sizeof(int64_t[101]));
    for (long i = 0; i < n; i++) {
        memcpy(before[i + 1], before[i], sizeof(int64_t[101]));
        before[i + 1][nums[i]] += 1;
    }
    int64_t *answers = malloc(sizeof(int64_t) * (size_t)q);
    for (long k = 0; k < q; k++) {
        int64_t l = queries[k][0], r = queries[k][1];
        int64_t best = -1, last = 0;
        for (int64_t v = 1; v < 101; v++) {
            if (before[r + 1][v] > before[l][v]) {
                if (last > 0 && (best < 0 || v - last < best)) best = v - last;
                last = v;
            }
        }
        answers[k] = best;
    }
    free(before);
    return answers;
}

static int64_t seed = 1906;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static int64_t nums[100000];
    for (long i = 0; i < 100000; i++) nums[i] = 1 + next_random() % 100;
    static int64_t sets[8][20000][2];
    for (int s = 0; s < 8; s++) {
        for (long k = 0; k < 20000; k++) {
            int64_t l = next_random() % 99000;
            sets[s][k][0] = l;
            sets[s][k][1] = l + next_random() % 1000;
        }
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 20; i++) {
        int64_t *a = min_difference(nums, 100000, sets[(check + i) % 8], 20000);
        for (long k = 0; k < 20000; k++) check = (check * 31 + a[k] + 1) % 1000000007;
        free(a);
    }
    printf("20 calls: checksum %lld\n", (long long)check);
    return 0;
}
