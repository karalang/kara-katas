// LeetCode #3310 -- the bench, in C, the same as methods.kara:
// breadth-first from k over the invocations marks the suspicious
// methods; a call into them from outside keeps everything, otherwise
// the rest remain. The call lists are growable arrays per method, the
// queue a ring buffer, and the drawn pairs kept in an open-addressing
// set.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int64_t *items; int64_t len, cap; } Vec;

static void vec_push(Vec *v, int64_t x) {
    if (v->len == v->cap) {
        v->cap = v->cap ? v->cap * 2 : 4;
        v->items = realloc(v->items, (size_t)v->cap * sizeof(int64_t));
    }
    v->items[v->len++] = x;
}

// the remaining methods into `left`; the invocations as pairs
static void remaining_methods(int64_t n, int64_t k, const int64_t *inv, int64_t m, Vec *left) {
    Vec *calls = calloc((size_t)n, sizeof(Vec));
    for (int64_t i = 0; i < m; i++) vec_push(&calls[inv[2 * i]], inv[2 * i + 1]);
    char *suspicious = calloc((size_t)n, 1);
    int64_t cap = 16, head = 0, size = 0;
    int64_t *queue = malloc((size_t)cap * sizeof(int64_t));
    suspicious[k] = 1;
    queue[0] = k;
    size = 1;
    while (size > 0) {
        int64_t at = queue[head];
        head = (head + 1) % cap;
        size--;
        for (int64_t j = 0; j < calls[at].len; j++) {
            int64_t next = calls[at].items[j];
            if (!suspicious[next]) {
                suspicious[next] = 1;
                if (size == cap) {
                    int64_t *grown = malloc((size_t)cap * 2 * sizeof(int64_t));
                    for (int64_t t = 0; t < size; t++) grown[t] = queue[(head + t) % cap];
                    free(queue);
                    queue = grown;
                    head = 0;
                    cap *= 2;
                }
                queue[(head + size) % cap] = next;
                size++;
            }
        }
    }
    int invaded = 0;
    for (int64_t i = 0; i < m; i++) {
        if (!suspicious[inv[2 * i]] && suspicious[inv[2 * i + 1]]) {
            invaded = 1;
            break;
        }
    }
    left->len = 0;
    for (int64_t x = 0; x < n; x++) {
        if (invaded || !suspicious[x]) vec_push(left, x);
    }
    for (int64_t i = 0; i < n; i++) free(calls[i].items);
    free(calls);
    free(suspicious);
    free(queue);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

#define SLOTS (1 << 18)

int main(void) {
    // 6 projects of 100000 methods, the constraints' most, in groups of 8
    // that call only forward within the group, with 100000 distinct
    // invocations, each asked about 8 methods k; all drawn before any is
    // answered
    const int64_t n = 100000;
    int64_t seed = 3310;
    int64_t *invs[6];
    int64_t ks[6][8];
    int64_t *slots = malloc(SLOTS * sizeof(int64_t));
    for (int p = 0; p < 6; p++) {
        int64_t *inv = malloc((size_t)n * 2 * sizeof(int64_t));
        int64_t len = 0;
        memset(slots, 0xff, SLOTS * sizeof(int64_t));
        while (len < n) {
            int64_t group = next_random(&seed) % (n / 8);
            int64_t a = group * 8 + next_random(&seed) % 8;
            int64_t b = group * 8 + next_random(&seed) % 8;
            if (a < b) {
                int64_t key = a * n + b;
                uint64_t h = ((uint64_t)key * 0x9E3779B97F4A7C15ULL) >> 46;
                while (slots[h] != -1 && slots[h] != key) h = (h + 1) & (SLOTS - 1);
                if (slots[h] == -1) {
                    slots[h] = key;
                    inv[2 * len] = a;
                    inv[2 * len + 1] = b;
                    len++;
                }
            }
        }
        invs[p] = inv;
        for (int q = 0; q < 8; q++) ks[p][q] = next_random(&seed) % n;
    }
    int64_t count = 0, check = 0;
    Vec left = {0};
    for (int p = 0; p < 6; p++) {
        for (int q = 0; q < 8; q++) {
            remaining_methods(n, ks[p][q], invs[p], n, &left);
            int64_t total = 0;
            for (int64_t i = 0; i < left.len; i++) total += left.items[i];
            count += left.len;
            check = (check * 31 + left.len + total % 1000000007) % 1000000007;
        }
    }
    printf("6 projects of %lld methods, 8 questions each: %lld methods left, checksum %lld\n",
           (long long)n, (long long)count, (long long)check);
    for (int p = 0; p < 6; p++) free(invs[p]);
    free(slots);
    free(left.items);
    return 0;
}
