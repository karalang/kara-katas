// LeetCode #3119 -- the ★ arm in C: the runs of potholes counted by
// length, then taken longest first while the money lasts.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_potholes(const char *road, int64_t n, int64_t budget) {
    int64_t *runs = calloc((size_t)n + 1, sizeof(int64_t));
    int64_t length = 0;
    for (int64_t i = 0; i < n; i++) {
        if (road[i] == 'x') {
            length++;
        } else if (length > 0) {
            runs[length]++;
            length = 0;
        }
    }
    if (length > 0) runs[length]++;
    int64_t left = budget, fixed = 0;
    for (int64_t k = n; k >= 1; k--) {
        int64_t count = runs[k];
        while (count > 0 && left > 1) {
            int64_t take = k < left - 1 ? k : left - 1;
            fixed += take;
            left -= take + 1;
            count--;
        }
    }
    free(runs);
    return fixed;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t count = 10, n = 1000000, seed = 3119;
    char **roads = malloc(sizeof(char *) * (size_t)count);
    for (int64_t r = 0; r < count; r++) {
        int64_t holes = 1 + r % 9;
        roads[r] = malloc((size_t)n);
        for (int64_t i = 0; i < n; i++) roads[r][i] = next_random(&seed) % 10 < holes ? 'x' : '.';
    }
    int64_t budgets[3] = {1000, 100000, 700000};
    int64_t check = 0;
    for (int64_t r = 0; r < count; r++)
        for (int b = 0; b < 3; b++) check = (check * 31 + max_potholes(roads[r], n, budgets[b])) % 1000000007;
    printf("%lld roads of %lld places at three budgets: checksum %lld\n", (long long)count, (long long)n, (long long)check);
    for (int64_t r = 0; r < count; r++) free(roads[r]);
    free(roads);
    return 0;
}
