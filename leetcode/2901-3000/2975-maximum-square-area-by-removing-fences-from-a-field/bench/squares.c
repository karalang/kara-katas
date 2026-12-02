// LeetCode #2975: Maximum Square Area by Removing Fences From a Field --
// the bench twin of squares.kara: every horizontal gap in a set, every
// vertical gap looked up in it, the largest found squared. The set is an
// open-addressing hash table with linear probing, rebuilt for each field.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 50
#define K 600
#define ROUNDS 3

static int64_t *table;
static size_t cap;

static size_t slot(int64_t x) {
    uint64_t h = (uint64_t)x * 0x9E3779B97F4A7C15ull;
    return (size_t)(h >> 20) & (cap - 1);
}

static void insert(int64_t x) {
    size_t i = slot(x);
    while (table[i] != 0) {
        if (table[i] == x) return;
        i = (i + 1) & (cap - 1);
    }
    table[i] = x;
}

static int contains(int64_t x) {
    size_t i = slot(x);
    while (table[i] != 0) {
        if (table[i] == x) return 1;
        i = (i + 1) & (cap - 1);
    }
    return 0;
}

static int64_t abs64(int64_t x) { return x < 0 ? -x : x; }

// gaps are never 0, so 0 marks an empty slot
static int64_t maximize_square_area(int64_t m, int64_t n, const int64_t *h, int hk, const int64_t *v, int vk) {
    int64_t hs[K + 2], vs[K + 2];
    memcpy(hs, h, hk * sizeof(int64_t));
    hs[hk] = 1;
    hs[hk + 1] = m;
    memcpy(vs, v, vk * sizeof(int64_t));
    vs[vk] = 1;
    vs[vk + 1] = n;
    int hn = hk + 2, vn = vk + 2;
    size_t want = (size_t)hn * hn;
    cap = 16;
    while (cap < want) cap <<= 1;
    table = calloc(cap, sizeof(int64_t));
    for (int i = 0; i < hn; i++)
        for (int j = i + 1; j < hn; j++) insert(abs64(hs[i] - hs[j]));
    int64_t side = 0;
    for (int i = 0; i < vn; i++)
        for (int j = i + 1; j < vn; j++) {
            int64_t gap = abs64(vs[i] - vs[j]);
            if (gap > side && contains(gap)) side = gap;
        }
    free(table);
    if (side == 0) return -1;
    return side * side % 1000000007;
}

static int64_t seed = 2975;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int fences(int k, int64_t side, int64_t *places) {
    int len = 0;
    if (side > 2)
        for (int i = 0; i < k; i++) {
            int64_t wide = next_random() * 32768;
            wide += next_random();
            places[len++] = 2 + wide % (side - 2);
        }
    qsort(places, len, sizeof(int64_t), cmp);
    int out = 0;
    for (int i = 0; i < len; i++)
        if (out == 0 || places[out - 1] != places[i]) places[out++] = places[i];
    for (int i = out - 1; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        int64_t t = places[i];
        places[i] = places[j];
        places[j] = t;
    }
    return out;
}

static int64_t hf[COUNT][K], vf[COUNT][K];
static int hl[COUNT], vl[COUNT];

int main(void) {
    int64_t m = 1000000000, n = 999999999;
    for (int c = 0; c < COUNT; c++) {
        hl[c] = fences(K, m, hf[c]);
        vl[c] = fences(K, n, vf[c]);
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + maximize_square_area(m, n, hf[c], hl[c], vf[c], vl[c]) + round) % 1000000007;
    printf("%d fields with %d fences each way, %d rounds: checksum %lld\n", COUNT, K, ROUNDS, (long long)check);
    return 0;
}
