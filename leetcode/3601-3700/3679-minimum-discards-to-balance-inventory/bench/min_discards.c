/*
 * Bench for LeetCode #3679: the star arm on
 * 20 cases generated in the loop. Each case
 * is 100000 arrivals -- the length ceiling
 * -- drawn from about 100 types by the LCG
 * seeded 3679, state = (state * 1103515245
 * + 12345) % 2147483648, continuing across
 * cases, one step per arrival giving type 1
 * + (state / 65536) % 100, with w = 1000
 * and m = 5: a type expects about 10
 * arrivals per window against a cap of 5
 * kept, so over half of all arrivals are
 * discarded and both the keep and discard
 * paths run hot. Each case runs the full
 * star arm, the sliding-window Map counts
 * with kept flags. Generation is inside the
 * timed region for every implementation.
 * The sink folds every answer as check =
 * (check * 131 + ans) % 1000000007 and
 * prints "20 cases: checksum N". C has no
 * hash map, so the window counts live in a
 * small open-addressing table (linear
 * probing, capacity 512, at most 100 types
 * in this workload) and the arrivals and
 * kept flags in flat static arrays; the
 * sliding window and greedy decision are
 * the star arm's.
 */

#include <stdio.h>
#include <stdint.h>
#include <string.h>

typedef int64_t i64;

#define MOD 1000000007LL
#define MAXN 100000
#define TABLE_CAP 512

typedef struct {
    i64 key;
    i64 count;
    int used;
} Slot;

static i64 arrivals[MAXN];
static unsigned char kept[MAXN];
static Slot table[TABLE_CAP];

static i64 *count_slot(i64 key) {
    uint64_t h = (uint64_t)key
        * 11400714819323198485ULL;
    size_t idx = (size_t)(h >> 55)
        & (TABLE_CAP - 1);
    while (table[idx].used
            && table[idx].key != key) {
        idx = (idx + 1) & (TABLE_CAP - 1);
    }
    table[idx].used = 1;
    table[idx].key = key;
    return &table[idx].count;
}

static i64 min_arrivals_to_discard(
        i64 n, i64 w, i64 m) {
    memset(table, 0, sizeof(table));
    memset(kept, 0, sizeof(kept));
    i64 discards = 0;
    for (i64 i = 0; i < n; i++) {
        if (i >= w && kept[i - w]) {
            *count_slot(arrivals[i - w]) -= 1;
        }
        i64 *c = count_slot(arrivals[i]);
        if (*c < m) {
            kept[i] = 1;
            *c += 1;
        } else {
            discards++;
        }
    }
    return discards;
}

int main(void) {
    i64 state = 3679;
    i64 check = 0;
    for (i64 c = 0; c < 20; c++) {
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245LL
                + 12345) % 2147483648LL;
            arrivals[i] =
                1 + (state / 65536) % 100;
        }
        i64 ans = min_arrivals_to_discard(
            MAXN, 1000, 5);
        check = (check * 131 + ans) % MOD;
    }
    printf("20 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
