// LeetCode #3002: Maximum Size of a Set After Removals -- the bench twin
// of removals.kara: each side keeps as many of its own values as fit,
// the values both hold fill the rest, and the set never passes n. C has
// no hash set, so each set is an open-addressing table of 65536 slots.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 50
#define N 20000
#define ROUNDS 50
#define SLOTS 65536

typedef struct {
    int64_t keys[SLOTS];
    char used[SLOTS];
    int64_t len;
} HashSet;

static int64_t slot_of(const HashSet *s, int64_t x) {
    int64_t i = (int64_t)(((uint64_t)x * 0x9E3779B97F4A7C15ULL) >> 48);
    while (s->used[i] && s->keys[i] != x) i = (i + 1) & (SLOTS - 1);
    return i;
}

static void set_fill(HashSet *s, const int64_t *xs, int n) {
    memset(s->used, 0, sizeof s->used);
    s->len = 0;
    for (int i = 0; i < n; i++) {
        int64_t k = slot_of(s, xs[i]);
        if (!s->used[k]) {
            s->used[k] = 1;
            s->keys[k] = xs[i];
            s->len++;
        }
    }
}

static int set_contains(const HashSet *s, int64_t x) { return s->used[slot_of(s, x)]; }

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

static HashSet s1, s2;

static int64_t maximum_set_size(const int64_t *nums1, const int64_t *nums2, int n) {
    set_fill(&s1, nums1, n);
    set_fill(&s2, nums2, n);
    int64_t common = 0;
    for (int64_t i = 0; i < SLOTS; i++) {
        if (s1.used[i] && set_contains(&s2, s1.keys[i])) common++;
    }
    int64_t only1 = min64(s1.len - common, n / 2);
    int64_t only2 = min64(s2.len - common, n / 2);
    return min64(only1 + only2 + common, n);
}

static int64_t seed = 3002;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t *a = malloc(sizeof(int64_t) * COUNT * N);
    int64_t *b = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t top = c % 2 == 0 ? 10000 : 1000000000;
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            a[(int64_t)c * N + i] = 1 + (hi * 32768 + next_random()) % top;
        }
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            b[(int64_t)c * N + i] = 1 + (hi * 32768 + next_random()) % top;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            check = (check * 31 + maximum_set_size(a + (int64_t)c * N, b + (int64_t)c * N, N) + round) % 1000000007;
        }
    }
    printf("%d pairs of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(a);
    free(b);
    return 0;
}
