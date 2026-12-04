// LeetCode #3355 -- the bench in C, the ★ arm: a difference array of the
// ranges, its running sum the reach of each place, and every place
// needing at least its value.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define ROUNDS 400

static int is_zero_array(const int64_t *nums, int64_t n, const int64_t (*queries)[2], int64_t q) {
    int64_t *delta = calloc(n + 1, sizeof(int64_t));
    for (int64_t j = 0; j < q; j++) {
        delta[queries[j][0]] += 1;
        delta[queries[j][1] + 1] -= 1;
    }
    int64_t reach = 0;
    int ok = 1;
    for (int64_t i = 0; i < n; i++) {
        reach += delta[i];
        if (reach < nums[i]) {
            ok = 0;
            break;
        }
    }
    free(delta);
    return ok;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 10^5 random ranges over 10^5 places, the constraints' most, drawn
    // once, and each value its place's reach; then 400 rounds, each setting
    // one place to its reach plus 0 or 1 by turns and answering again
    int64_t seed = 3355;
    static int64_t queries[N][2];
    for (int64_t j = 0; j < N; j++) {
        int64_t a = next_random(&seed) % N;
        int64_t b = next_random(&seed) % N;
        queries[j][0] = a < b ? a : b;
        queries[j][1] = a < b ? b : a;
    }
    static int64_t delta[N + 1];
    for (int64_t j = 0; j < N; j++) {
        delta[queries[j][0]] += 1;
        delta[queries[j][1] + 1] -= 1;
    }
    static int64_t exact[N];
    static int64_t nums[N];
    int64_t reach = 0;
    for (int64_t i = 0; i < N; i++) {
        reach += delta[i];
        exact[i] = reach;
        nums[i] = reach;
    }
    int64_t trues = 0;
    int64_t check = 0;
    for (int64_t r = 0; r < ROUNDS; r++) {
        int64_t at = r * 7919 % N;
        nums[at] = exact[at] + r % 2;
        int64_t got = is_zero_array(nums, N, (const int64_t (*)[2])queries, N);
        nums[at] = exact[at];
        trues += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    printf("%d rounds over %d ranges: %lld true, checksum %lld\n", ROUNDS, N, (long long)trues, (long long)check);
    return 0;
}
