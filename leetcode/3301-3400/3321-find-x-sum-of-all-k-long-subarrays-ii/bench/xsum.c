// LeetCode #3321 -- the bench in C, the ★ arm: two ordered sets of
// (count, value) pairs, `top` the x best with their sum kept and `rest`
// the others; a value's pair taken out before its count changes and put
// back after, and the two rebalanced. 12 arrays of 100000 numbers.
// C has no ordered set, so each set is a treap written out, its key the
// pair packed into one integer (count, then value); the counts are in a
// hash table written out, where a value whose count falls to 0 keeps its
// slot at 0 rather than being removed.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { int64_t key; uint32_t prio; int32_t left, right; } Node;

static Node *pool;
static int32_t used, free_list = -1;
static uint32_t rng = 2463534242u;
static int found;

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

// takes `key` out if it is there, setting `found`
static int32_t erase(int32_t t, int64_t key) {
    if (t < 0) return t;
    if (key < pool[t].key) { pool[t].left = erase(pool[t].left, key); return t; }
    if (key > pool[t].key) { pool[t].right = erase(pool[t].right, key); return t; }
    found = 1;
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

static int64_t lowest(int32_t t) {
    while (pool[t].left >= 0) t = pool[t].left;
    return pool[t].key;
}

static int64_t highest(int32_t t) {
    while (pool[t].right >= 0) t = pool[t].right;
    return pool[t].key;
}

static int64_t pack(int64_t count, int64_t value) { return count << 32 | value; }
static int64_t worth(int64_t key) { return (key >> 32) * (key & 0xffffffff); }

typedef struct {
    int32_t top, rest;
    int64_t top_len, rest_len;
    int64_t sum, x;
} Window;

static void take_out(Window *w, int64_t pair) {
    found = 0;
    w->top = erase(w->top, pair);
    if (found) {
        w->top_len--;
        w->sum -= worth(pair);
    } else {
        found = 0;
        w->rest = erase(w->rest, pair);
        if (found) w->rest_len--;
    }
}

static void put_in(Window *w, int64_t pair) {
    w->top = insert(w->top, pair);
    w->top_len++;
    w->sum += worth(pair);
    if (w->top_len > w->x) {
        int64_t low = lowest(w->top);
        w->top = erase(w->top, low);
        w->top_len--;
        w->sum -= worth(low);
        w->rest = insert(w->rest, low);
        w->rest_len++;
    }
}

static void settle(Window *w) {
    while (w->top_len < w->x && w->rest_len > 0) {
        int64_t high = highest(w->rest);
        w->rest = erase(w->rest, high);
        w->rest_len--;
        put_in(w, high);
    }
    if (w->top_len > 0 && w->rest_len > 0) {
        int64_t low = lowest(w->top), high = highest(w->rest);
        if (high > low) {
            w->top = erase(w->top, low);
            w->top_len--;
            w->sum -= worth(low);
            w->rest = erase(w->rest, high);
            w->rest = insert(w->rest, low);
            put_in(w, high);
        }
    }
}

#define TABLE (1 << 18)
static int64_t keys[TABLE], counts[TABLE];

static int64_t *slot(int64_t key) {
    uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ull >> (64 - 18);
    while (keys[h] != -1 && keys[h] != key) h = (h + 1) & (TABLE - 1);
    if (keys[h] == -1) { keys[h] = key; counts[h] = 0; }
    return &counts[h];
}

static int64_t find_x_sum(const int64_t *nums, int64_t n, int64_t k, int64_t x, int64_t *sums) {
    for (int i = 0; i < TABLE; i++) keys[i] = -1;
    used = 0;
    free_list = -1;
    Window w = { -1, -1, 0, 0, 0, x };
    int64_t len = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t v = nums[i];
        int64_t *c = slot(v);
        if (*c > 0) take_out(&w, pack(*c, v));
        *c += 1;
        put_in(&w, pack(*c, v));
        if (i >= k) {
            int64_t u = nums[i - k];
            int64_t *d = slot(u);
            take_out(&w, pack(*d, u));
            *d -= 1;
            if (*d > 0) {
                w.rest = insert(w.rest, pack(*d, u));
                w.rest_len++;
            }
        }
        settle(&w);
        if (i + 1 >= k) sums[len++] = w.sum;
    }
    return len;
}

static int64_t seed = 3321;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t draw(int64_t top) {
    int64_t a = next_random();
    int64_t b = next_random();
    return 1 + (a * 32768 + b) % top;
}

int main(void) {
    // 12 arrays of 100000 numbers, the constraints' most, each from 1 to a
    // top of 10^9, 10^4 or 100 in turn, with k from 1 to 100000 and x from
    // 1 to the smaller of k and 1000, all drawn before any is answered
    enum { CASES = 12, N = 100000 };
    static int64_t nums[CASES][N], ks[CASES], xs[CASES], sums[N];
    const int64_t tops[3] = { 1000000000, 10000, 100 };
    pool = malloc((2 * N + 8) * sizeof *pool);
    for (int i = 0; i < CASES; i++) {
        int64_t top = tops[i % 3];
        for (int j = 0; j < N; j++) nums[i][j] = draw(top);
        ks[i] = 1 + next_random() % N;
        xs[i] = 1 + next_random() % (ks[i] < 1000 ? ks[i] : 1000);
    }
    int64_t total = 0, check = 0;
    for (int i = 0; i < CASES; i++) {
        int64_t len = find_x_sum(nums[i], N, ks[i], xs[i], sums);
        for (int64_t j = 0; j < len; j++) {
            total += sums[j];
            check = (check * 31 + sums[j]) % 1000000007;
        }
    }
    printf("%d arrays of 100000 numbers: sum %lld, checksum %lld\n", CASES, (long long)total,
           (long long)check);
    free(pool);
    return 0;
}
