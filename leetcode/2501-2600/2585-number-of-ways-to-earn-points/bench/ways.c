// LeetCode #2585: Number of Ways to Earn Points -- the ★ arm in C,
// benched: the same bounded knapsack and the same workload as ways.kara.

#include <stdint.h>
#include <stdio.h>

#define MOD 1000000007

typedef struct { int64_t count, marks; } kind;

static int64_t ways_to_reach_target(int64_t target, const kind *types, int n) {
    static int64_t ways[1001];
    for (int64_t t = 0; t <= target; t++) ways[t] = 0;
    ways[0] = 1;
    for (int i = 0; i < n; i++) {
        for (int64_t t = target; t >= 1; t--) {
            for (int64_t j = 1; j <= types[i].count && j * types[i].marks <= t; j++) {
                ways[t] = (ways[t] + ways[t - j * types[i].marks]) % MOD;
            }
        }
    }
    return ways[target];
}

static int64_t seed = 2585;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static kind draw(void) {
    int64_t c = next_random() % 50 + 1;
    return (kind){c, next_random() % 50 + 1};
}

int main(void) {
    kind sets[4][50];
    for (int s = 0; s < 4; s++)
        for (int i = 0; i < 50; i++) sets[s][i] = draw();
    int64_t count = 4, check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int s = 0; s < 4; s++) {
            int64_t at = next_random() % 50;
            sets[s][at] = draw();
        }
        int64_t start = check % count;
        for (int64_t i = 0; i < count; i++) {
            int64_t target = next_random() % 501 + 500;
            check = (check * 31 + ways_to_reach_target(target, sets[(start + i) % count], 50) + pass) % 1000000007;
        }
    }
    printf("10 passes over 4 sets of 50 types, targets to 1000: checksum %lld\n", (long long)check);
    return 0;
}
