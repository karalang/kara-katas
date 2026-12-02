// LeetCode #3072 bench -- the ★ arm: the values ranked by a sorted copy
// without repeats, one Fenwick tree of counts per array, and
// greaterCount as the length minus the count up to the value's rank.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static void add(int64_t *tree, int64_t len, int64_t rank) {
    for (int64_t i = rank; i < len; i += i & -i) tree[i]++;
}

static int64_t at_most(const int64_t *tree, int64_t rank) {
    int64_t sum = 0;
    for (int64_t i = rank; i > 0; i -= i & -i) sum += tree[i];
    return sum;
}

// smallest index whose value is not below v, plus one
static int64_t rank_of(const int64_t *ranks, int64_t m, int64_t v) {
    int64_t lo = 0, hi = m;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (ranks[mid] < v) lo = mid + 1;
        else hi = mid;
    }
    return lo + 1;
}

static void result_array(const int64_t *nums, int64_t n, int64_t *out) {
    int64_t *ranks = malloc(sizeof(int64_t) * (size_t)n);
    memcpy(ranks, nums, sizeof(int64_t) * (size_t)n);
    qsort(ranks, (size_t)n, sizeof(int64_t), cmp);
    int64_t m = 0;
    for (int64_t i = 0; i < n; i++)
        if (m == 0 || ranks[m - 1] != ranks[i]) ranks[m++] = ranks[i];
    int64_t *tree1 = calloc((size_t)m + 1, sizeof(int64_t)), *tree2 = calloc((size_t)m + 1, sizeof(int64_t));
    int64_t *arr1 = malloc(sizeof(int64_t) * (size_t)n), *arr2 = malloc(sizeof(int64_t) * (size_t)n);
    int64_t len1 = 0, len2 = 0;
    arr1[len1++] = nums[0];
    arr2[len2++] = nums[1];
    add(tree1, m + 1, rank_of(ranks, m, nums[0]));
    add(tree2, m + 1, rank_of(ranks, m, nums[1]));
    for (int64_t i = 2; i < n; i++) {
        int64_t v = nums[i], r = rank_of(ranks, m, v);
        int64_t greater1 = len1 - at_most(tree1, r), greater2 = len2 - at_most(tree2, r);
        if (greater1 > greater2 || (greater1 == greater2 && len1 <= len2)) {
            arr1[len1++] = v;
            add(tree1, m + 1, r);
        } else {
            arr2[len2++] = v;
            add(tree2, m + 1, r);
        }
    }
    memcpy(out, arr1, sizeof(int64_t) * (size_t)len1);
    memcpy(out + len1, arr2, sizeof(int64_t) * (size_t)len2);
    free(ranks); free(tree1); free(tree2); free(arr1); free(arr2);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t count = 8, n = 100000, seed = 3072;
    int64_t **arrays = malloc(sizeof(int64_t *) * (size_t)count);
    for (int64_t a = 0; a < count; a++) {
        arrays[a] = malloc(sizeof(int64_t) * (size_t)n);
        for (int64_t i = 0; i < n; i++) {
            int64_t hi = next_random(&seed);
            arrays[a][i] = 1 + (hi * 32768 + next_random(&seed)) % 1000000000;
        }
    }
    int64_t *out = malloc(sizeof(int64_t) * (size_t)n);
    int64_t check = 0;
    for (int64_t a = 0; a < count; a++) {
        result_array(arrays[a], n, out);
        for (int64_t i = 0; i < n; i++) check = (check * 31 + out[i] % 1000003 * (i + 1)) % 1000000007;
    }
    printf("%lld arrays of %lld values: checksum %lld\n", (long long)count, (long long)n, (long long)check);
    for (int64_t a = 0; a < count; a++) free(arrays[a]);
    free(arrays);
    free(out);
    return 0;
}
