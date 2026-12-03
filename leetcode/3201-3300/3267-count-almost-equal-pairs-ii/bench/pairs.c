// LeetCode #3267 -- the bench, in C, the same as pairs.kara: sorted
// ascending, each number lists every value up to two swaps of its own
// digits make, itself included, in a fresh open-addressing set, and
// counts how many earlier numbers hold one of them from a table of
// counts.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 10
#define LEN 2000

static int64_t seed = 3267;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// a small open-addressing table from i64 keys to i64 counts; a set uses
// the keys only. Capacity a power of two, never more than half full.
typedef struct {
    int64_t *keys, *counts;
    char *used;
    int64_t capacity, size;
} Table;

static Table table_new(int64_t capacity) {
    Table t = {malloc(sizeof(int64_t) * capacity), calloc(capacity, sizeof(int64_t)), calloc(capacity, 1), capacity, 0};
    return t;
}

static void table_free(Table *t) {
    free(t->keys);
    free(t->counts);
    free(t->used);
}

static int64_t slot(const Table *t, int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ULL;
    int64_t i = (int64_t)(h >> 40) & (t->capacity - 1);
    while (t->used[i] && t->keys[i] != key) i = (i + 1) & (t->capacity - 1);
    return i;
}

static void table_grow(Table *t) {
    Table bigger = table_new(t->capacity * 2);
    for (int64_t i = 0; i < t->capacity; i++)
        if (t->used[i]) {
            int64_t s = slot(&bigger, t->keys[i]);
            bigger.used[s] = 1;
            bigger.keys[s] = t->keys[i];
            bigger.counts[s] = t->counts[i];
            bigger.size++;
        }
    table_free(t);
    *t = bigger;
}

// adds delta to key's count, inserting it when absent
static void table_add(Table *t, int64_t key, int64_t delta) {
    if ((t->size + 1) * 2 > t->capacity) table_grow(t);
    int64_t s = slot(t, key);
    if (!t->used[s]) {
        t->used[s] = 1;
        t->keys[s] = key;
        t->counts[s] = 0;
        t->size++;
    }
    t->counts[s] += delta;
}

static int64_t table_get(const Table *t, int64_t key) {
    int64_t s = slot(t, key);
    return t->used[s] ? t->counts[s] : 0;
}

static int64_t value_of(const int64_t *digits, int d) {
    int64_t v = 0;
    for (int i = 0; i < d; i++) v = v * 10 + digits[i];
    return v;
}

static Table reachable(int64_t x) {
    // x and every value one or two exchanges of its digits make
    int64_t digits[24];
    int d = 0;
    for (int64_t rest = x; rest > 0; rest /= 10) digits[d++] = rest % 10;
    for (int i = 0; i < d / 2; i++) {
        int64_t t = digits[i];
        digits[i] = digits[d - 1 - i];
        digits[d - 1 - i] = t;
    }
    Table values = table_new(8);
    table_add(&values, x, 1);
    for (int i = 0; i < d; i++)
        for (int j = i + 1; j < d; j++) {
            int64_t t = digits[i];
            digits[i] = digits[j];
            digits[j] = t;
            table_add(&values, value_of(digits, d), 1);
            for (int p = 0; p < d; p++)
                for (int q = p + 1; q < d; q++) {
                    int64_t u = digits[p];
                    digits[p] = digits[q];
                    digits[q] = u;
                    table_add(&values, value_of(digits, d), 1);
                    u = digits[p];
                    digits[p] = digits[q];
                    digits[q] = u;
                }
            t = digits[i];
            digits[i] = digits[j];
            digits[j] = t;
        }
    return values;
}

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t count_pairs(const int64_t *nums, int64_t n) {
    int64_t *sorted = malloc(sizeof(int64_t) * n);
    memcpy(sorted, nums, sizeof(int64_t) * n);
    qsort(sorted, n, sizeof(int64_t), cmp_i64);
    Table seen = table_new(8);
    int64_t pairs = 0;
    for (int64_t k = 0; k < n; k++) {
        Table values = reachable(sorted[k]);
        for (int64_t i = 0; i < values.capacity; i++)
            if (values.used[i]) pairs += table_get(&seen, values.keys[i]);
        table_free(&values);
        table_add(&seen, sorted[k], 1);
    }
    table_free(&seen);
    free(sorted);
    return pairs;
}

static int64_t shuffled(int64_t value, int64_t swaps_wanted) {
    // value with up to swaps_wanted random pairs of its digits exchanged,
    // its leading zeros then dropped; never 0
    char text[24];
    int n = snprintf(text, sizeof text, "%lld", (long long)value);
    int64_t digits[24];
    for (int i = 0; i < n; i++) digits[i] = text[i] - '0';
    for (int64_t s = 0; s < swaps_wanted; s++) {
        int64_t a = next_random() % n;
        int64_t b = next_random() % n;
        int64_t t = digits[a];
        digits[a] = digits[b];
        digits[b] = t;
    }
    int64_t result = 0;
    for (int i = 0; i < n; i++) result = result * 10 + digits[i];
    return result == 0 ? value : result;
}

int main(void) {
    // 10 arrays of 2000 numbers below 10^7, each up to four swaps of one
    // of a handful of 7-digit bases, all drawn before any is answered
    int64_t bases[5] = {1234567, 1100220, 1002003, 9876543, 5050505};
    int64_t **arrays = malloc(sizeof(int64_t *) * CASES);
    for (int c = 0; c < CASES; c++) {
        arrays[c] = malloc(sizeof(int64_t) * LEN);
        for (int i = 0; i < LEN; i++) {
            int64_t b = bases[next_random() % 5];
            int64_t w = next_random() % 5;
            arrays[c][i] = shuffled(b, w);
        }
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t pairs = count_pairs(arrays[c], LEN);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    for (int c = 0; c < CASES; c++) free(arrays[c]);
    free(arrays);
    printf("10 arrays of 2000 numbers: pair sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
