// LeetCode #3365 -- the bench in C, the ★ arm: s and t each cut into k
// pieces of the same length, counted in a hash table of its own (open
// addressing, FNV-1a), each piece copied into a key of its own as the ★
// arm's map does, up for each piece of s and down for each piece of t,
// every count back at 0.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 200000
#define PASSES 30

typedef struct {
    char *key;
    int64_t count;
} Slot;

static uint64_t fnv(const char *p, int64_t m) {
    uint64_t h = 14695981039346656037ULL;
    for (int64_t i = 0; i < m; i++) {
        h ^= (unsigned char)p[i];
        h *= 1099511628211ULL;
    }
    return h;
}

static void bump(Slot *slots, uint64_t mask, const char *p, int64_t m, int64_t by) {
    uint64_t at = fnv(p, m) & mask;
    while (slots[at].key != NULL) {
        if (memcmp(slots[at].key, p, m) == 0) {
            slots[at].count += by;
            return;
        }
        at = (at + 1) & mask;
    }
    slots[at].key = malloc(m);
    memcpy(slots[at].key, p, m);
    slots[at].count = by;
}

static int is_possible_to_rearrange(const char *s, const char *t, int64_t n, int64_t k) {
    int64_t m = n / k;
    uint64_t cap = 1;
    while (cap < 4 * (uint64_t)k) cap <<= 1;
    Slot *slots = calloc(cap, sizeof(Slot));
    for (int64_t i = 0; i < n; i += m) {
        bump(slots, cap - 1, s + i, m, 1);
        bump(slots, cap - 1, t + i, m, -1);
    }
    int ok = 1;
    for (uint64_t i = 0; i < cap; i++) {
        if (slots[i].key != NULL) {
            if (slots[i].count != 0) ok = 0;
            free(slots[i].key);
        }
    }
    free(slots);
    return ok;
}

// ---- the bench ---------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 2 * 10^5 letters from the first 3, the constraints' most, and t as
    // s's pieces of 40 letters in another order, both drawn once; then 30
    // passes over every piece length m that divides 2 * 10^5, answering
    // with k = n / m
    int64_t seed = 3365;
    static char s[N + 1], t[N + 1];
    for (int64_t i = 0; i < N; i++) s[i] = (char)(97 + next_random(&seed) % 3);
    static int64_t order[N / 40];
    int64_t count_pieces = N / 40;
    for (int64_t p = 0; p < count_pieces; p++) order[p] = p;
    for (int64_t i = count_pieces - 1; i > 0; i--) {
        int64_t j = next_random(&seed) % (i + 1);
        int64_t x = order[i];
        order[i] = order[j];
        order[j] = x;
    }
    for (int64_t p = 0; p < count_pieces; p++) memcpy(t + p * 40, s + order[p] * 40, 40);
    int64_t lengths[64], count_lengths = 0;
    for (int64_t m = 1; m <= N; m++)
        if (N % m == 0) lengths[count_lengths++] = m;
    int64_t count = 0, check = 0;
    for (int pass = 0; pass < PASSES; pass++) {
        for (int64_t q = 0; q < count_lengths; q++) {
            int got = is_possible_to_rearrange(s, t, N, N / lengths[q]);
            if (got) count++;
            check = (check * 31 + (got ? 2 : 1)) % 1000000007;
        }
    }
    printf("%lld rounds over %d letters: %lld true, checksum %lld\n", (long long)(PASSES * count_lengths), N, (long long)count, (long long)check);
    return 0;
}
