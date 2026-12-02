// LeetCode #2949: Count Beautiful Substrings II -- C mirror of
// beauty.kara (★): each prefix counted in a hash table (open addressing)
// keyed by its balance and its vowels modulo the least `m` whose square
// `k` divides.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int64_t a, b, count; int used; } slot;

static uint64_t mix(int64_t a, int64_t b) {
    uint64_t h = (uint64_t)a * 0x9E3779B97F4A7C15ULL ^ ((uint64_t)b + 0x632BE59BD9B4E019ULL);
    h ^= h >> 31;
    h *= 0xBF58476D1CE4E5B9ULL;
    return h ^ (h >> 29);
}

static int64_t beautiful_substrings(const char *s, int64_t n, int64_t k) {
    int64_t m = 1;
    while (m * m % k != 0) m++;
    uint64_t cap = 1;
    while (cap < (uint64_t)(2 * n + 2)) cap <<= 1;
    slot *table = calloc(cap, sizeof(slot));
    int64_t balance = 0, vowels = 0, count = 0;
    for (int64_t i = -1; i < n; i++) {
        if (i >= 0) {
            char c = s[i];
            if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') { balance++; vowels++; }
            else balance--;
        }
        int64_t a = balance, b = vowels % m;
        uint64_t h = mix(a, b) & (cap - 1);
        while (table[h].used && (table[h].a != a || table[h].b != b)) h = (h + 1) & (cap - 1);
        if (!table[h].used) { table[h].used = 1; table[h].a = a; table[h].b = b; }
        count += table[h].count;
        table[h].count++;
    }
    free(table);
    return count;
}

static int64_t seed = 2949;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 100, rounds = 3, n = 50000;
    const char *alphabet = "abecidofug";
    char *texts = malloc(n * count);
    int64_t *ks = malloc(sizeof(int64_t) * count);
    for (int64_t c = 0; c < count; c++) {
        for (int64_t j = 0; j < n; j++) texts[c * n + j] = alphabet[next_random() % 10];
        ks[c] = 1 + next_random() % 1000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + beautiful_substrings(texts + c * n, n, ks[c]) + round) % 1000000007;
    printf("%lld strings of 50000 letters, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(texts); free(ks);
    return 0;
}
