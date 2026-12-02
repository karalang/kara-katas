// LeetCode #2547 bench, C: the ★ arm (the last subarray grown leftwards
// from each end, its trimmed length kept as it grows) over 20 arrays of
// 1000 values, 10 passes.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define ARRAYS 20
#define LEN 1000

static int64_t seed = 2547;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t min_cost(const int64_t *nums, int64_t n, int64_t k) {
    static int64_t best[LEN + 1], seen[LEN];
    best[0] = 0;
    for (int64_t end = 1; end <= n; end++) {
        memset(seen, 0, sizeof(int64_t) * n);
        int64_t trimmed = 0, least = INT64_MAX;
        for (int64_t start = end - 1; start >= 0; start--) {
            int64_t v = nums[start];
            seen[v]++;
            if (seen[v] == 2) trimmed += 2;
            else if (seen[v] > 2) trimmed += 1;
            int64_t c = best[start] + k + trimmed;
            if (c < least) least = c;
        }
        best[end] = least;
    }
    return best[n];
}

int main(void) {
    static int64_t arrays[ARRAYS][LEN];
    for (int a = 0; a < ARRAYS; a++)
        for (int i = 0; i < LEN; i++) arrays[a][i] = next_random() % 200;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % ARRAYS, k = pass * 3 + 1;
        for (int64_t i = 0; i < ARRAYS; i++) {
            int64_t a = min_cost(arrays[(start + i) % ARRAYS], LEN, k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    printf("10 passes over 20 arrays of 1000 values: checksum %lld\n", (long long)check);
    return 0;
}
