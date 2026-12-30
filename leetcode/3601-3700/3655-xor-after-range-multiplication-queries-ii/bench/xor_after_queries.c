/*
 * Bench for LeetCode #3655: the star
 * arm on 8 cases generated in the loop.
 * Each case has n = q = 12000, drawn
 * from the LCG seeded 3655 -- state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536 --
 * continuing across cases. First nums,
 * 1 + draw % 1000000. Then each query:
 * l uniform in 0..11999, r uniform in
 * l..11999, k uniform in 1..64, v =
 * 1 + draw % 100000, which the draw's
 * range caps at 32768. Every stride is
 * at or below the bound isqrt(12000) + 1
 * = 110, so this is the small-stride
 * batching workload the II variant
 * exists for: each query becomes two
 * residue-chain events (one a modular
 * inverse by Fermat), and the sweep
 * touches every chain of every stride
 * 1..64. Generation is inside the timed
 * region for every implementation. The
 * sink folds every answer as check =
 * (check * 131 + ans) % 1000000007 and
 * prints "8 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

#define MOD 1000000007LL
#define N 12000
#define Q 12000
#define BOUND 110

static i64 nums[N];
static i64 queries[Q][4];
static i64 a[N];

typedef struct {
    i64 t;
    i64 v;
} Event;

typedef struct {
    Event *data;
    int len;
    int cap;
} Vec;

static Vec events[BOUND + 1][BOUND];

static void vec_push(Vec *vec, i64 t, i64 v) {
    if (vec->len == vec->cap) {
        vec->cap = vec->cap ? vec->cap * 2 : 16;
        vec->data = realloc(vec->data,
            vec->cap * sizeof(Event));
    }
    vec->data[vec->len].t = t;
    vec->data[vec->len].v = v;
    vec->len++;
}

static int cmp_event(const void *x, const void *y) {
    i64 tx = ((const Event *)x)->t;
    i64 ty = ((const Event *)y)->t;
    if (tx < ty) return -1;
    if (tx > ty) return 1;
    return 0;
}

static i64 mod_pow(i64 base, i64 exp) {
    i64 result = 1;
    i64 b = base % MOD;
    while (exp > 0) {
        if (exp % 2 == 1) {
            result = (result * b) % MOD;
        }
        b = (b * b) % MOD;
        exp /= 2;
    }
    return result;
}

static i64 xor_after_queries(void) {
    for (i64 i = 0; i < N; i++) {
        a[i] = nums[i];
    }
    for (i64 k = 0; k <= BOUND; k++) {
        for (i64 res = 0; res < k; res++) {
            events[k][res].len = 0;
        }
    }
    for (i64 j = 0; j < Q; j++) {
        i64 l = queries[j][0];
        i64 r = queries[j][1];
        i64 k = queries[j][2];
        i64 v = queries[j][3];
        if (k > BOUND) {
            for (i64 idx = l; idx <= r; idx += k) {
                a[idx] = (a[idx] * v) % MOD;
            }
        } else {
            i64 res = l % k;
            i64 t1 = (l - res) / k;
            i64 t2 = (r - res) / k;
            vec_push(&events[k][res], t1, v);
            if (t2 + 1 <= (N - 1 - res) / k) {
                vec_push(&events[k][res], t2 + 1,
                    mod_pow(v, MOD - 2));
            }
        }
    }
    for (i64 k = 1; k <= BOUND; k++) {
        for (i64 res = 0; res < k; res++) {
            Vec *ev = &events[k][res];
            if (ev->len == 0) {
                continue;
            }
            qsort(ev->data, ev->len,
                sizeof(Event), cmp_event);
            i64 cur = 1;
            int ptr = 0;
            i64 t = 0;
            for (i64 idx = res; idx < N;
                    idx += k, t++) {
                while (ptr < ev->len
                        && ev->data[ptr].t == t) {
                    cur = (cur * ev->data[ptr].v)
                        % MOD;
                    ptr++;
                }
                if (cur != 1) {
                    a[idx] = (a[idx] * cur) % MOD;
                }
            }
        }
    }
    i64 ans = 0;
    for (i64 i = 0; i < N; i++) {
        ans ^= a[i];
    }
    return ans;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3655;
    i64 check = 0;
    for (i64 c = 0; c < 8; c++) {
        for (i64 i = 0; i < N; i++) {
            nums[i] = 1
                + next_random(&state) % 1000000;
        }
        for (i64 j = 0; j < Q; j++) {
            i64 l = next_random(&state) % N;
            i64 r = l + next_random(&state)
                % (N - l);
            i64 k = 1 + next_random(&state) % 64;
            i64 v = 1
                + next_random(&state) % 100000;
            queries[j][0] = l;
            queries[j][1] = r;
            queries[j][2] = k;
            queries[j][3] = v;
        }
        i64 ans = xor_after_queries();
        check = (check * 131 + ans) % MOD;
    }
    printf("8 cases: checksum %lld\n", check);
    return 0;
}
