// LeetCode #2902: Count of Sub-Multisets With Bounded Sum -- the bench's
// C mirror (see bounded.kara). The values are below 200, so a count
// table indexed by value stands in for the sorted map.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL

static int64_t seed = 2902;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t count_sub_multisets(const int64_t *nums, int n, int64_t l, int64_t r) {
    int64_t total = 0, times[200] = {0};
    for (int i = 0; i < n; i++) {
        total += nums[i];
        times[nums[i]]++;
    }
    int64_t *ways = calloc((size_t)total + 1, sizeof *ways);
    int64_t *next = malloc(((size_t)total + 1) * sizeof *next);
    ways[0] = 1;
    for (int64_t v = 1; v < 200; v++) {
        int64_t c = times[v];
        if (c == 0) continue;
        for (int64_t s = 0; s <= total; s++) {
            int64_t running = ways[s];
            if (s >= v) running += next[s - v];
            if (s >= (c + 1) * v) running -= ways[s - (c + 1) * v];
            next[s] = (running % MOD + MOD) % MOD;
        }
        int64_t *t = ways;
        ways = next;
        next = t;
    }
    int64_t count = 0;
    for (int64_t s = l; s <= r && s <= total; s++) count = (count + ways[s]) % MOD;
    free(ways);
    free(next);
    return count * (times[0] + 1) % MOD;
}

int main(void) {
    enum { COUNT = 10, ROUNDS = 4, N = 200 };
    static int64_t nums[COUNT][N], ls[COUNT], rs[COUNT];
    for (int c = 0; c < COUNT; c++) {
        int64_t sum = 0;
        for (int i = 0; i < N; i++) {
            nums[c][i] = next_random() % 200;
            sum += nums[c][i];
        }
        ls[c] = next_random() % (sum / 2);
        rs[c] = ls[c] + next_random() % (sum - ls[c] + 1);
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t got = count_sub_multisets(nums[c], N, ls[c], rs[c]);
            total = (total + got) % MOD;
            check = (check * 31 + got + round) % MOD;
        }
    printf("%d cases of %d, %d rounds: counts total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    return 0;
}
