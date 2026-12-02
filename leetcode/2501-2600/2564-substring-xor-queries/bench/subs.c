// LeetCode #2564 bench, C: the ★ arm (every value of up to 30 bits mapped
// to its first shortest place, then each query looked up) over 20 strings
// of 5000 bits, 10 passes. The map is an open-addressing hash table,
// cleared between strings by a generation stamp.
#include <stdint.h>
#include <stdio.h>

#define STRINGS 20
#define BITS 5000
#define QUERIES 100
#define SLOTS (1 << 19)

static int64_t seed = 2564;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t keys[SLOTS], ls[SLOTS], rs[SLOTS];
static int32_t stamp[SLOTS];
static int32_t generation = 0;

static int64_t slot_of(int64_t key) {
    uint64_t h = ((uint64_t)key * 0x9E3779B97F4A7C15ull) >> 45;
    while (stamp[h] == generation && keys[h] != key) h = (h + 1) & (SLOTS - 1);
    return (int64_t)h;
}

static void put_first(int64_t key, int64_t l, int64_t r) {
    int64_t h = slot_of(key);
    if (stamp[h] != generation) {
        stamp[h] = generation;
        keys[h] = key;
        ls[h] = l;
        rs[h] = r;
    }
}

static void substring_xor_queries(const char *s, int64_t n, int64_t queries[][2], int64_t q, int64_t out[][2]) {
    generation++;
    for (int64_t i = 0; i < n; i++) {
        if (s[i] == '0') {
            put_first(0, i, i);
            continue;
        }
        int64_t value = 0;
        int64_t end = n < i + 30 ? n : i + 30;
        for (int64_t j = i; j < end; j++) {
            value = value * 2 + (s[j] - '0');
            put_first(value, i, j);
        }
    }
    for (int64_t k = 0; k < q; k++) {
        int64_t h = slot_of(queries[k][0] ^ queries[k][1]);
        if (stamp[h] == generation) {
            out[k][0] = ls[h];
            out[k][1] = rs[h];
        } else {
            out[k][0] = -1;
            out[k][1] = -1;
        }
    }
}

int main(void) {
    static char strings[STRINGS][BITS];
    for (int k = 0; k < STRINGS; k++)
        for (int i = 0; i < BITS; i++) strings[k][i] = next_random() % 2 == 0 ? '1' : '0';
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int k = 0; k < STRINGS; k++) {
            int64_t at = next_random() % BITS;
            strings[k][at] = strings[k][at] == '0' ? '1' : '0';
        }
        int64_t start = check % STRINGS;
        for (int64_t i = 0; i < STRINGS; i++) {
            int64_t qs[QUERIES][2], out[QUERIES][2];
            for (int k = 0; k < QUERIES; k++) {
                qs[k][0] = wide_random() % 1048576;
                qs[k][1] = wide_random() % 1048576;
            }
            substring_xor_queries(strings[(start + i) % STRINGS], BITS, qs, QUERIES, out);
            for (int k = 0; k < QUERIES; k++)
                check = (check * 31 + (out[k][0] + 1) * 7 + out[k][1] + 1 + pass) % 1000000007;
        }
    }
    printf("10 passes over 20 strings of 5000 bits: checksum %lld\n", (long long)check);
    return 0;
}
