// LeetCode #3265 -- sorted ascending, a number is almost equal to an
// earlier, no larger one exactly when one swap of its own digits (or
// none) gives it: the larger has at least as many digits, and a swap
// that moves a 0 to the front shortens it. So each number lists every
// value its single swaps make, itself included, and counts how many
// earlier numbers hold one of them. O(n log n + n d^2)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 4500
#define LEN 100

static int64_t seed = 3265;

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

static Table swaps(int64_t x) {
    // x and every value one exchange of two of its digits makes
    char digits[24];
    int n = snprintf(digits, sizeof digits, "%lld", (long long)x);
    Table values = table_new(8);
    table_add(&values, x, 1);
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            char swapped[24];
            memcpy(swapped, digits, n + 1);
            char c = swapped[i];
            swapped[i] = swapped[j];
            swapped[j] = c;
            table_add(&values, strtoll(swapped, NULL, 10), 1);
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
        Table values = swaps(sorted[k]);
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
    // 4500 arrays of 100 numbers, the constraints' most, each number 0
    // to 2 random swaps of one of four 7-digit bases, all drawn before any
    // is answered
    int64_t bases[4] = {1000000, 1020304, 1234567, 9876500};
    int64_t **arrays = malloc(sizeof(int64_t *) * CASES);
    for (int c = 0; c < CASES; c++) {
        arrays[c] = malloc(sizeof(int64_t) * LEN);
        for (int i = 0; i < LEN; i++) {
            int64_t b = bases[next_random() % 4];
            int64_t w = next_random() % 3;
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
    printf("4500 arrays of 100 numbers: pair sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
