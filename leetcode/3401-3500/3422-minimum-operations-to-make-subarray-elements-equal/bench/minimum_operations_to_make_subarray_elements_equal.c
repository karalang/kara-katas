// LeetCode #3422 bench -- C: the star arm (a sliding
// window split into two ordered multisets with sums)
// on 5 arrays from the LCG, each 100000 values in
// -1000000..1000000 (two draws combined, since one
// draw only reaches 32767), k = 50000. The checksum
// folds in each answer. Generation is inside the
// timed region. C has no ordered map, so each
// multiset is a treap written out, keyed by value
// with the count in the node.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t key;
    int64_t count;
    uint32_t prio;
    int32_t left, right;
} Node;

/* one pool for both treaps; nodes dropped by an erase
   are simply left in the pool until the next query
   resets it, so it is sized for every insert of a
   query landing on a fresh key */
static Node *pool;
static int32_t used;
static uint32_t rng = 2463534242u;

static uint32_t xorshift(void) {
    rng ^= rng << 13;
    rng ^= rng >> 17;
    rng ^= rng << 5;
    return rng;
}

static int32_t rotate_right(int32_t t) {
    int32_t l = pool[t].left;
    pool[t].left = pool[l].right;
    pool[l].right = t;
    return l;
}

static int32_t rotate_left(int32_t t) {
    int32_t r = pool[t].right;
    pool[t].right = pool[r].left;
    pool[r].left = t;
    return r;
}

/* add delta (+1 or -1) to key's count; a count that
   reaches 0 drops the node */
static int32_t bump(int32_t t, int64_t key, int64_t delta) {
    if (t < 0) {
        int32_t node = used++;
        pool[node].key = key;
        pool[node].count = delta;
        pool[node].prio = xorshift();
        pool[node].left = -1;
        pool[node].right = -1;
        return node;
    }
    if (key == pool[t].key) {
        pool[t].count += delta;
        if (pool[t].count > 0) {
            return t;
        }
        /* erase: rotate the node down until it is a leaf */
        if (pool[t].left < 0 && pool[t].right < 0) {
            return -1;
        }
        if (pool[t].right < 0 ||
            (pool[t].left >= 0 &&
             pool[pool[t].left].prio < pool[pool[t].right].prio)) {
            t = rotate_right(t);
            pool[t].right = bump(pool[t].right, key, 0);
        } else {
            t = rotate_left(t);
            pool[t].left = bump(pool[t].left, key, 0);
        }
        return t;
    }
    if (key < pool[t].key) {
        pool[t].left = bump(pool[t].left, key, delta);
        if (pool[t].left >= 0 &&
            pool[pool[t].left].prio < pool[t].prio) {
            t = rotate_right(t);
        }
    } else {
        pool[t].right = bump(pool[t].right, key, delta);
        if (pool[t].right >= 0 &&
            pool[pool[t].right].prio < pool[t].prio) {
            t = rotate_left(t);
        }
    }
    return t;
}

static int64_t treap_min(int32_t t) {
    while (pool[t].left >= 0) {
        t = pool[t].left;
    }
    return pool[t].key;
}

static int64_t treap_max(int32_t t) {
    while (pool[t].right >= 0) {
        t = pool[t].right;
    }
    return pool[t].key;
}

typedef struct {
    int32_t lo, hi;
    int64_t lo_n, hi_n, lo_sum, hi_sum;
} Window;

static int64_t window_median(const Window *w) {
    return w->lo_n == 0 ? 0 : treap_max(w->lo);
}

static void window_rebalance(Window *w) {
    int64_t target = (w->lo_n + w->hi_n + 1) / 2;
    while (w->lo_n > target) {
        int64_t v = window_median(w);
        w->lo = bump(w->lo, v, -1);
        w->hi = bump(w->hi, v, 1);
        w->lo_n -= 1;
        w->hi_n += 1;
        w->lo_sum -= v;
        w->hi_sum += v;
    }
    while (w->lo_n < target && w->hi_n > 0) {
        int64_t v = treap_min(w->hi);
        w->hi = bump(w->hi, v, -1);
        w->lo = bump(w->lo, v, 1);
        w->hi_n -= 1;
        w->lo_n += 1;
        w->hi_sum -= v;
        w->lo_sum += v;
    }
}

static void window_add(Window *w, int64_t x) {
    if (w->lo_n == 0 || x <= window_median(w)) {
        w->lo = bump(w->lo, x, 1);
        w->lo_n += 1;
        w->lo_sum += x;
    } else {
        w->hi = bump(w->hi, x, 1);
        w->hi_n += 1;
        w->hi_sum += x;
    }
    window_rebalance(w);
}

static void window_remove(Window *w, int64_t x) {
    if (x <= window_median(w)) {
        w->lo = bump(w->lo, x, -1);
        w->lo_n -= 1;
        w->lo_sum -= x;
    } else {
        w->hi = bump(w->hi, x, -1);
        w->hi_n -= 1;
        w->hi_sum -= x;
    }
    window_rebalance(w);
}

static int64_t minimum_operations(const int64_t *nums, int64_t n,
                                  int64_t k) {
    if (k <= 0 || k > n) {
        return 0;
    }
    used = 0;
    Window w = {-1, -1, 0, 0, 0, 0};
    int64_t ans = -1;
    for (int64_t i = 0; i < n; i++) {
        if (i >= k) {
            window_remove(&w, nums[i - k]);
        }
        window_add(&w, nums[i]);
        if (i + 1 >= k) {
            int64_t med = window_median(&w);
            int64_t c = med * w.lo_n - w.lo_sum + w.hi_sum -
                        med * w.hi_n;
            if (ans < 0 || c < ans) {
                ans = c;
            }
        }
    }
    return ans;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 3422;
    int64_t check = 0;
    int64_t *nums = malloc(100000 * sizeof(int64_t));
    /* inserts per query: one add per element plus at
       most one rebalance move per slide step */
    pool = malloc(300000 * sizeof(Node));
    for (int q = 0; q < 5; q++) {
        for (int i = 0; i < 100000; i++) {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            nums[i] = (a * 32768 + b) % 2000001 - 1000000;
        }
        int64_t got = minimum_operations(nums, 100000, 50000);
        check = (check * 131 + got) % 1000000007;
    }
    free(nums);
    free(pool);
    printf("5 queries: checksum %lld\n", (long long)check);
    return 0;
}
