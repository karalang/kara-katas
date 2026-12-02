// LeetCode #1847: Closest Room -- the bench in C: the ★ arm, with the open
// ids in a treap written out, as C has no ordered set, over 30 calls, each
// on the first 50000 to 99999 of one list of 10^5 rooms, with ids up to
// 10^7 given out of order and sizes up to 10^7, and on 10^4 queries from
// one list of 10^5, both built once, each call's rooms and the place of its
// queries drawn from the checksum so far. Each call is handed its own copy
// of its rooms and queries, each as its own two-number array, as
// LeetCode's C signature takes them.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { int64_t key; uint32_t prio; int32_t left, right; } Node;

static Node *pool;
static int32_t used;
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
        pool[used] = (Node){ key, xorshift(), -1, -1 };
        return used++;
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

// the largest key <= key, or -1
static int64_t floor_of(int32_t t, int64_t key) {
    int64_t best = -1;
    while (t >= 0) {
        if (pool[t].key <= key) { best = pool[t].key; t = pool[t].right; }
        else t = pool[t].left;
    }
    return best;
}

// the smallest key >= key, or -1
static int64_t ceiling_of(int32_t t, int64_t key) {
    int64_t best = -1;
    while (t >= 0) {
        if (pool[t].key >= key) { best = pool[t].key; t = pool[t].left; }
        else t = pool[t].right;
    }
    return best;
}

static int64_t **sort_rows;

static int by_size_desc(const void *a, const void *b) {
    int64_t x = sort_rows[*(const int64_t *)a][1], y = sort_rows[*(const int64_t *)b][1];
    int64_t i = *(const int64_t *)a, j = *(const int64_t *)b;
    if (x != y) return (x < y) - (x > y);
    return (i > j) - (i < j);
}

static int64_t *closest_room(int64_t **rooms, int64_t n, int64_t **queries, int64_t k) {
    int64_t *by_size = malloc(n * sizeof *by_size);
    for (int64_t i = 0; i < n; i++) by_size[i] = i;
    sort_rows = rooms;
    qsort(by_size, n, sizeof *by_size, by_size_desc);
    int64_t *asked = malloc(k * sizeof *asked);
    for (int64_t i = 0; i < k; i++) asked[i] = i;
    sort_rows = queries;
    qsort(asked, k, sizeof *asked, by_size_desc);
    pool = malloc(n * sizeof *pool);
    used = 0;
    int32_t root = -1;
    int64_t *answer = malloc(k * sizeof *answer);
    int64_t next = 0;
    for (int64_t s = 0; s < k; s++) {
        int64_t q = asked[s];
        int64_t preferred = queries[q][0], least = queries[q][1];
        while (next < n && rooms[by_size[next]][1] >= least) {
            root = insert(root, rooms[by_size[next]][0]);
            next++;
        }
        int64_t b = floor_of(root, preferred), a = ceiling_of(root, preferred);
        if (b >= 0 && a >= 0) answer[q] = a - preferred < preferred - b ? a : b;
        else if (b >= 0) answer[q] = b;
        else answer[q] = a;
    }
    free(pool); free(by_size); free(asked);
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t wide_random(int64_t *seed) {
    int64_t high = next_random(seed);
    return high * 32768 + next_random(seed);
}

static int64_t **copy_rows(int64_t **rows, int64_t n) {
    int64_t **out = malloc(n * sizeof *out);
    for (int64_t i = 0; i < n; i++) {
        out[i] = malloc(2 * sizeof **out);
        out[i][0] = rows[i][0]; out[i][1] = rows[i][1];
    }
    return out;
}

static void free_rows(int64_t **rows, int64_t n) {
    for (int64_t i = 0; i < n; i++) free(rows[i]);
    free(rows);
}

int main(void) {
    int64_t seed = 1847;
    int64_t *ids = malloc(100000 * sizeof *ids);
    for (int64_t i = 0; i < 100000; i++) ids[i] = i * 97 + 1 + next_random(&seed) % 97;
    for (int64_t i = 99999; i >= 1; i--) {
        int64_t j = wide_random(&seed) % (i + 1);
        int64_t t = ids[i]; ids[i] = ids[j]; ids[j] = t;
    }
    int64_t **rooms = malloc(100000 * sizeof *rooms);
    for (int64_t i = 0; i < 100000; i++) {
        rooms[i] = malloc(2 * sizeof **rooms);
        rooms[i][0] = ids[i];
        rooms[i][1] = 1 + wide_random(&seed) % 10000000;
    }
    int64_t **queries = malloc(100000 * sizeof *queries);
    for (int64_t i = 0; i < 100000; i++) {
        queries[i] = malloc(2 * sizeof **queries);
        queries[i][0] = 1 + wide_random(&seed) % 10000000;
        queries[i][1] = 1 + wide_random(&seed) % 10000000;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 30; call++) {
        int64_t n = 50000 + (check + call) % 50000;
        int64_t start = (check * 7 + call) % 90000;
        int64_t **r = copy_rows(rooms, n), **q = copy_rows(queries + start, 10000);
        int64_t *answer = closest_room(r, n, q, 10000);
        for (int64_t i = 0; i < 10000; i++) check = (check * 31 + answer[i] + 1) % 1000000007;
        free(answer); free_rows(r, n); free_rows(q, 10000);
    }
    printf("30 calls: checksum %lld\n", (long long)check);
    return 0;
}
