// LeetCode #3160 -- the ★ arm in C: two hash maps, each ball's colour and
// each colour's count of balls, a colour dropped when its count reaches
// 0, the distinct colours the second map's size. The maps are open
// addressing with linear probing and backward-shift deletion.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define Q 100000
#define CAP 262144

typedef struct {
    int64_t keys[CAP];
    int64_t vals[CAP];
    unsigned char used[CAP];
    int64_t size;
} Map;

static size_t slot(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ULL;
    return (size_t)(h >> 46);
}

static void map_clear(Map *m) {
    memset(m->used, 0, sizeof m->used);
    m->size = 0;
}

static int64_t *map_get(Map *m, int64_t key) {
    for (size_t i = slot(key);; i = (i + 1) & (CAP - 1)) {
        if (!m->used[i]) return NULL;
        if (m->keys[i] == key) return &m->vals[i];
    }
}

static void map_put(Map *m, int64_t key, int64_t val) {
    size_t i = slot(key);
    while (m->used[i] && m->keys[i] != key) i = (i + 1) & (CAP - 1);
    if (!m->used[i]) {
        m->used[i] = 1;
        m->keys[i] = key;
        m->size++;
    }
    m->vals[i] = val;
}

static void map_remove(Map *m, int64_t key) {
    size_t i = slot(key);
    while (m->keys[i] != key) i = (i + 1) & (CAP - 1);
    m->used[i] = 0;
    m->size--;
    // shift back any entry that probed past the hole
    for (size_t j = (i + 1) & (CAP - 1); m->used[j]; j = (j + 1) & (CAP - 1)) {
        size_t home = slot(m->keys[j]);
        if (((j - home) & (CAP - 1)) >= ((j - i) & (CAP - 1))) {
            m->keys[i] = m->keys[j];
            m->vals[i] = m->vals[j];
            m->used[i] = 1;
            m->used[j] = 0;
            i = j;
        }
    }
}

static Map colour_of, balls_of;

static void query_results(int64_t limit, const int64_t (*queries)[2], int q, int64_t *answer) {
    (void)limit;
    map_clear(&colour_of);
    map_clear(&balls_of);
    for (int k = 0; k < q; k++) {
        int64_t ball = queries[k][0], colour = queries[k][1];
        int64_t *old = map_get(&colour_of, ball);
        if (old) {
            int64_t was = *old;
            int64_t left = *map_get(&balls_of, was) - 1;
            if (left == 0) map_remove(&balls_of, was);
            else map_put(&balls_of, was, left);
        }
        map_put(&colour_of, ball, colour);
        int64_t *n = map_get(&balls_of, colour);
        map_put(&balls_of, colour, (n ? *n : 0) + 1);
        answer[k] = balls_of.size;
    }
}

static int64_t seed = 3160;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t draw(int64_t top) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % top;
}

int main(void) {
    static int64_t queries[4][Q][2];
    static int64_t answer[Q];
    static const int64_t balls[4] = {1000000001, 1000000001, 10, 100};
    static const int64_t colours[4] = {1000000000, 10, 1000000000, 100};
    for (int c = 0; c < 4; c++)
        for (int k = 0; k < Q; k++) {
            queries[c][k][0] = draw(balls[c]);
            queries[c][k][1] = 1 + draw(colours[c]);
        }
    int64_t total = 0, check = 0;
    for (int r = 0; r < 30; r++) {
        for (int c = 0; c < 4; c++) {
            query_results(balls[c] - 1, (const int64_t (*)[2])queries[c], Q, answer);
            for (int k = 0; k < Q; k++) {
                total += answer[k];
                check = (check * 31 + answer[k]) % 1000000007;
            }
        }
    }
    printf("4 runs of 100000 queries, 30 rounds: %lld in all, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
