// LeetCode #2998: Minimum Number of Operations to Make X and Y Equal --
// the bench twin of steps.kara: above y, the walk down against the four
// ways to a multiple of 5 or 11 and a division, memoized in a small
// open-addressing hash table, emptied for each pair.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 1000000
#define ROUNDS 20
#define SLOTS 256

static int64_t keys[SLOTS], values[SLOTS];
static int used[SLOTS], touched[SLOTS], ntouched;

static int find(int64_t x) {
    int s = (int)((uint64_t)(x * 0x9E3779B97F4A7C15ULL) >> 56);
    while (used[s] && keys[s] != x) s = (s + 1) & (SLOTS - 1);
    return s;
}

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

static int64_t fewest(int64_t x, int64_t y) {
    if (x <= y) return y - x;
    int s = find(x);
    if (used[s]) return values[s];
    int64_t best = x - y;
    const int64_t ds[2] = {5, 11};
    for (int i = 0; i < 2; i++) {
        int64_t d = ds[i];
        int64_t down = x % d;
        best = min64(best, down + 1 + fewest(x / d, y));
        best = min64(best, d - down + 1 + fewest(x / d + 1, y));
    }
    s = find(x);
    used[s] = 1;
    keys[s] = x;
    values[s] = best;
    touched[ntouched++] = s;
    return best;
}

static int64_t minimum_operations_to_make_equal(int64_t x, int64_t y) {
    int64_t answer = fewest(x, y);
    for (int i = 0; i < ntouched; i++) used[touched[i]] = 0;
    ntouched = 0;
    return answer;
}

static int64_t seed = 2998;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t *xs = malloc(sizeof(int64_t) * COUNT);
    int64_t *ys = malloc(sizeof(int64_t) * COUNT);
    for (int i = 0; i < COUNT; i++) {
        xs[i] = 1 + next_random() % 10000;
        ys[i] = 1 + next_random() % 10000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int i = 0; i < COUNT; i++) {
            check = (check * 31 + minimum_operations_to_make_equal(xs[i], ys[i]) + round) % 1000000007;
        }
    }
    printf("%d pairs up to 10000, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(xs);
    free(ys);
    return 0;
}
