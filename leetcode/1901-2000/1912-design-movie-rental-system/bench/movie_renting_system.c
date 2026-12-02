// LeetCode #1912: Design Movie Rental System --
// the bench in C: the ★ arm over 12 rounds, as movie_renting_system.kara.
// C has no ordered set, so each set is a treap written out, its key a
// tuple packed into one integer (price, then shop, then movie); each
// copy's price is in a hash table written out, and each movie's set is
// found by its number.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { int64_t key; uint32_t prio; int32_t left, right; } Node;

static Node *pool;
static int32_t used, free_list = -1;
static uint32_t rng = 2463534242u;

static uint32_t xorshift(void) {
    rng ^= rng << 13; rng ^= rng >> 17; rng ^= rng << 5;
    return rng;
}

static int32_t rotate_right(int32_t t) {
    int32_t l = pool[t].left;
    pool[t].left = pool[l].right; pool[l].right = t;
    return l;
}

static int32_t rotate_left(int32_t t) {
    int32_t r = pool[t].right;
    pool[t].right = pool[r].left; pool[r].left = t;
    return r;
}

static int32_t insert(int32_t t, int64_t key) {
    if (t < 0) {
        int32_t at;
        if (free_list >= 0) { at = free_list; free_list = pool[at].left; }
        else at = used++;
        pool[at] = (Node){ key, xorshift(), -1, -1 };
        return at;
    }
    if (key < pool[t].key) {
        pool[t].left = insert(pool[t].left, key);
        if (pool[pool[t].left].prio > pool[t].prio) t = rotate_right(t);
    } else if (key > pool[t].key) {
        pool[t].right = insert(pool[t].right, key);
        if (pool[pool[t].right].prio > pool[t].prio) t = rotate_left(t);
    }
    return t;
}

static int32_t erase(int32_t t, int64_t key) {
    if (t < 0) return t;
    if (key < pool[t].key) { pool[t].left = erase(pool[t].left, key); return t; }
    if (key > pool[t].key) { pool[t].right = erase(pool[t].right, key); return t; }
    int32_t l = pool[t].left, r = pool[t].right;
    if (l < 0 || r < 0) {
        pool[t].left = free_list; free_list = t;
        return l < 0 ? r : l;
    }
    if (pool[l].prio > pool[r].prio) {
        t = rotate_right(t);
        pool[t].right = erase(pool[t].right, key);
    } else {
        t = rotate_left(t);
        pool[t].left = erase(pool[t].left, key);
    }
    return t;
}

// the first `most` keys in order, into `out`; how many there were
static int take(int32_t t, int64_t *out, int got, int most) {
    if (t < 0 || got == most) return got;
    got = take(pool[t].left, out, got, most);
    if (got < most) out[got++] = pool[t].key;
    return take(pool[t].right, out, got, most);
}

#define SHOP_BITS 19
#define MOVIE_BITS 14
#define TABLE (1 << 18)

typedef struct {
    int32_t roots[10002];
    int32_t rented;
    int64_t keys[TABLE];
    int64_t prices[TABLE];
} System;

static int64_t *slot(System *s, int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ull >> (64 - 18);
    while (s->keys[h] != -1 && s->keys[h] != key) h = (h + 1) & (TABLE - 1);
    s->keys[h] = key;
    return &s->prices[h];
}

static void sys_new(System *s, int64_t (*entries)[3], int count) {
    for (int m = 0; m < 10002; m++) s->roots[m] = -1;
    s->rented = -1;
    for (int k = 0; k < TABLE; k++) s->keys[k] = -1;
    used = 0; free_list = -1;
    for (int k = 0; k < count; k++) {
        int64_t shop = entries[k][0], movie = entries[k][1], p = entries[k][2];
        s->roots[movie] = insert(s->roots[movie], p << SHOP_BITS | shop);
        *slot(s, shop << MOVIE_BITS | movie) = p;
    }
}

static int sys_search(System *s, int64_t movie, int64_t *out) {
    int64_t keys[5];
    int got = take(s->roots[movie], keys, 0, 5);
    for (int i = 0; i < got; i++) out[i] = keys[i] & ((1 << SHOP_BITS) - 1);
    return got;
}

static void sys_rent(System *s, int64_t shop, int64_t movie) {
    int64_t p = *slot(s, shop << MOVIE_BITS | movie);
    s->roots[movie] = erase(s->roots[movie], p << SHOP_BITS | shop);
    s->rented = insert(s->rented, (p << SHOP_BITS | shop) << MOVIE_BITS | movie);
}

static void sys_drop(System *s, int64_t shop, int64_t movie) {
    int64_t p = *slot(s, shop << MOVIE_BITS | movie);
    s->rented = erase(s->rented, (p << SHOP_BITS | shop) << MOVIE_BITS | movie);
    s->roots[movie] = insert(s->roots[movie], p << SHOP_BITS | shop);
}

// the report's pairs, shop and movie, flattened into `out`
static int sys_report(System *s, int64_t *out) {
    int64_t keys[5];
    int got = take(s->rented, keys, 0, 5);
    for (int i = 0; i < got; i++) {
        out[2 * i] = keys[i] >> MOVIE_BITS & ((1 << SHOP_BITS) - 1);
        out[2 * i + 1] = keys[i] & ((1 << MOVIE_BITS) - 1);
    }
    return got;
}

static int64_t seed = 1912;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t fold(int64_t check, const int64_t *answer, int len) {
    int64_t c = (check * 31 + len) % 1000000007;
    for (int i = 0; i < len; i++) c = (c * 31 + answer[i] + 1) % 1000000007;
    return c;
}

#define COPIES 100000
#define CALLS 100000

static int64_t entries[4][COPIES][3];
static int64_t ops[4][CALLS][3];
static uint8_t held[300000][101];

int main(void) {
    pool = malloc(2 * COPIES * sizeof *pool);
    for (int w = 0; w < 4; w++) {
        for (int i = 0; i < 300000; i++)
            for (int m = 0; m < 101; m++) held[i][m] = 0;
        int count = 0;
        while (count < COPIES) {
            int64_t shop = next_random() % 300000;
            int64_t movie = 1 + next_random() % 100;
            if (!held[shop][movie]) {
                held[shop][movie] = 1;
                entries[w][count][0] = shop;
                entries[w][count][1] = movie;
                entries[w][count][2] = 1 + next_random() % 10000;
                count++;
            }
        }
        uint8_t *out_now = calloc(COPIES, 1);
        for (int c = 0; c < CALLS; c++) {
            int64_t kind = next_random() % 5;
            if (kind < 2) {
                ops[w][c][0] = 0;
                ops[w][c][1] = 1 + next_random() % 101;
            } else if (kind == 2) {
                ops[w][c][0] = 3;
            } else {
                int64_t k = next_random() % COPIES;
                ops[w][c][0] = out_now[k] ? 2 : 1;
                out_now[k] = !out_now[k];
                ops[w][c][1] = entries[w][k][0];
                ops[w][c][2] = entries[w][k][1];
            }
        }
        free(out_now);
    }
    System *s = malloc(sizeof *s);
    int64_t check = 0, answer[10];
    for (int64_t i = 0; i < 12; i++) {
        int w = (int)((check + i) % 4);
        sys_new(s, entries[w], COPIES);
        for (int c = 0; c < CALLS; c++) {
            int64_t *op = ops[w][c];
            if (op[0] == 0) {
                int got = sys_search(s, op[1], answer);
                check = fold(check, answer, got);
            } else if (op[0] == 1) {
                sys_rent(s, op[1], op[2]);
            } else if (op[0] == 2) {
                sys_drop(s, op[1], op[2]);
            } else {
                int got = sys_report(s, answer);
                for (int j = 0; j < got; j++) check = fold(check, answer + 2 * j, 2);
            }
        }
    }
    printf("12 rounds: checksum %lld\n", (long long)check);
    return 0;
}
