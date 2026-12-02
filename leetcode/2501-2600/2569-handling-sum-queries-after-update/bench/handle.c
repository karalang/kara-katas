/* LeetCode #2569: Handling Sum Queries After Update -- the ★ arm's lazy
 * flip segment tree, benched; mirrors handle.kara. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define ARRAYS 200
#define N 3000
#define Q 600

static int64_t seed = 2569;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t *ones;
static unsigned char *flip;

static void build(const int64_t *bits, int64_t node, int64_t lo, int64_t hi) {
    if (lo == hi) { ones[node] = bits[lo]; return; }
    int64_t mid = (lo + hi) / 2;
    build(bits, 2 * node, lo, mid);
    build(bits, 2 * node + 1, mid + 1, hi);
    ones[node] = ones[2 * node] + ones[2 * node + 1];
}

static void apply(int64_t node, int64_t lo, int64_t hi) {
    ones[node] = hi - lo + 1 - ones[node];
    flip[node] = !flip[node];
}

static void toggle(int64_t node, int64_t lo, int64_t hi, int64_t l, int64_t r) {
    if (r < lo || hi < l) return;
    if (l <= lo && hi <= r) { apply(node, lo, hi); return; }
    int64_t mid = (lo + hi) / 2;
    if (flip[node]) {
        apply(2 * node, lo, mid);
        apply(2 * node + 1, mid + 1, hi);
        flip[node] = 0;
    }
    toggle(2 * node, lo, mid, l, r);
    toggle(2 * node + 1, mid + 1, hi, l, r);
    ones[node] = ones[2 * node] + ones[2 * node + 1];
}

/* writes the reports to out, returns how many */
static int64_t handle_query(const int64_t *nums1, const int64_t *nums2, int64_t n,
                            int64_t (*queries)[3], int64_t q, int64_t *out) {
    ones = calloc(4 * n, sizeof(int64_t));
    flip = calloc(4 * n, 1);
    build(nums1, 1, 0, n - 1);
    int64_t sum = 0, k = 0;
    for (int64_t i = 0; i < n; i++) sum += nums2[i];
    for (int64_t i = 0; i < q; i++) {
        if (queries[i][0] == 1) toggle(1, 0, n - 1, queries[i][1], queries[i][2]);
        else if (queries[i][0] == 2) sum += queries[i][1] * ones[1];
        else out[k++] = sum;
    }
    free(ones);
    free(flip);
    return k;
}

int main(void) {
    static int64_t bits[ARRAYS][N], nums[ARRAYS][N];
    static int64_t queries[Q][3], out[Q];
    for (int a = 0; a < ARRAYS; a++) {
        for (int i = 0; i < N; i++) bits[a][i] = next_random() % 2;
        for (int i = 0; i < N; i++) nums[a][i] = next_random() * 31 % 1000000;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int a = 0; a < ARRAYS; a++) nums[a][next_random() % N] += pass;
        int64_t start = check % ARRAYS;
        for (int64_t i = 0; i < ARRAYS; i++) {
            for (int j = 0; j < Q; j++) {
                int64_t kind = next_random() % 3 + 1;
                if (kind == 1) {
                    int64_t a = next_random() % N, b = next_random() % N;
                    queries[j][0] = 1;
                    queries[j][1] = a < b ? a : b;
                    queries[j][2] = a < b ? b : a;
                } else if (kind == 2) {
                    queries[j][0] = 2;
                    queries[j][1] = next_random() * 31 % 1000000 + 1;
                    queries[j][2] = 0;
                } else {
                    queries[j][0] = 3; queries[j][1] = 0; queries[j][2] = 0;
                }
            }
            int64_t at = (start + i) % ARRAYS;
            int64_t k = handle_query(bits[at], nums[at], N, queries, Q, out);
            for (int64_t j = 0; j < k; j++) check = (check * 31 + out[j] % MOD + pass) % MOD;
        }
    }
    printf("10 passes over 200 arrays of 3000 bits: checksum %lld\n", (long long)check);
    return 0;
}
