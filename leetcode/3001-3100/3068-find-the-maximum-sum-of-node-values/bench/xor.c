// LeetCode #3068 -- the bench twin of xor.kara in C.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t maximum_value_sum(const int64_t *nums, int64_t n, int64_t k, const int64_t *edges) {
    (void)edges;
    int64_t sum = 0, taken = 0, least = INT64_MAX;
    for (int64_t i = 0; i < n; i++) {
        int64_t v = nums[i];
        int64_t gain = (v ^ k) - v;
        sum += v;
        if (gain > 0) {
            sum += gain;
            taken++;
        }
        int64_t size = gain < 0 ? -gain : gain;
        if (size < least) {
            least = size;
        }
    }
    return taken % 2 == 0 ? sum : sum - least;
}

static int64_t seed = 3068;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 100, size = 20000, rounds = 10;
    int64_t *cases = malloc(sizeof *cases * count * size);
    int64_t *trees = malloc(sizeof *trees * count * (size - 1) * 2);
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < size; i++) {
            int64_t hi = next_random();
            cases[c * size + i] = (hi * 32768 + next_random()) % 1000000001;
        }
        for (int64_t v = 1; v < size; v++) {
            trees[(c * (size - 1) + v - 1) * 2] = next_random() % v;
            trees[(c * (size - 1) + v - 1) * 2 + 1] = v;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            int64_t best = maximum_value_sum(cases + c * size, size, 1 + (round * 99991 + c * 7919) % 1000000000, trees + c * (size - 1) * 2);
            check = (check * 31 + best % 1000000007) % 1000000007;
        }
    }
    printf("%lld trees of %lld nodes, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)rounds, (long long)check);
    free(cases);
    free(trees);
    return 0;
}
