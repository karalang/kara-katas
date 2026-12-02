// Mirror of peaks.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100000
#define Q 100000

static int64_t seed = 3187;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void fenwick_add(int64_t *tree, int64_t size, int64_t i, int64_t delta) {
    for (int64_t k = i + 1; k < size; k += k & -k) tree[k] += delta;
}

// the sum of the flags at 0 .. i - 1
static int64_t fenwick_prefix(const int64_t *tree, int64_t i) {
    int64_t sum = 0;
    for (int64_t k = i; k > 0; k -= k & -k) sum += tree[k];
    return sum;
}

static int64_t is_peak(const int64_t *nums, int64_t n, int64_t i) {
    return i > 0 && i < n - 1 && nums[i] > nums[i - 1] && nums[i] > nums[i + 1];
}

// writes the counts to answers, returns how many
static int64_t count_of_peaks(const int64_t *given, int64_t n, int64_t (*queries)[3], int64_t q, int64_t *answers) {
    int64_t *nums = malloc(n * sizeof(int64_t));
    memcpy(nums, given, n * sizeof(int64_t));
    int64_t *tree = calloc(n + 1, sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) fenwick_add(tree, n + 1, i, is_peak(nums, n, i));
    int64_t count = 0;
    for (int64_t k = 0; k < q; k++) {
        int64_t *query = queries[k];
        if (query[0] == 1) {
            int64_t l = query[1], r = query[2];
            answers[count++] = r - l < 2 ? 0 : fenwick_prefix(tree, r) - fenwick_prefix(tree, l + 1);
        } else {
            int64_t i = query[1];
            int64_t lo = i - 1 > 0 ? i - 1 : 0, hi = i + 1 < n - 1 ? i + 1 : n - 1;
            for (int64_t j = lo; j <= hi; j++) fenwick_add(tree, n + 1, j, -is_peak(nums, n, j));
            nums[i] = query[2];
            for (int64_t j = lo; j <= hi; j++) fenwick_add(tree, n + 1, j, is_peak(nums, n, j));
        }
    }
    free(tree);
    free(nums);
    return count;
}

int main(void) {
    static int64_t nums[4][N];
    static int64_t queries[4][Q][3];
    static int64_t answers[Q];
    for (int t = 0; t < 4; t++) {
        for (int64_t i = 0; i < N; i++) {
            int64_t r = next_random() * 32768;
            r += next_random();
            nums[t][i] = 1 + r % 100000;
        }
        for (int64_t k = 0; k < Q; k++) {
            if (next_random() % 3 == 0) {
                int64_t i = next_random() % 100000;
                queries[t][k][0] = 2;
                queries[t][k][1] = i;
                queries[t][k][2] = 1 + next_random() % 100000;
            } else {
                int64_t a = next_random() % 100000;
                int64_t b = next_random() % 100000;
                queries[t][k][0] = 1;
                queries[t][k][1] = a < b ? a : b;
                queries[t][k][2] = a < b ? b : a;
            }
        }
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 3; round++) {
        for (int t = 0; t < 4; t++) {
            int64_t count = count_of_peaks(nums[t], N, queries[t], Q, answers);
            for (int64_t k = 0; k < count; k++) {
                total += answers[k];
                check = (check * 31 + answers[k] + 1) % 1000000007;
            }
        }
    }
    printf("4 arrays of 100000 values and 100000 queries, 3 rounds: count sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
