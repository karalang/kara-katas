// LeetCode #2657: Find the Prefix Common Array of Two Arrays -- the ★ arm
// in C, benched: each number counted as it appears in either array, the
// common count grown the second time a number is seen, and the same
// workload as common.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 500000

static int64_t seed = 2657;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t place(int64_t n) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % n;
}

static void swap(int64_t *v, int64_t i, int64_t j) {
    int64_t t = v[i];
    v[i] = v[j];
    v[j] = t;
}

static int64_t *find_the_prefix_common_array(const int64_t *a, const int64_t *b, int64_t n) {
    int64_t *seen = calloc(n + 1, sizeof(int64_t));
    int64_t *out = malloc(n * sizeof(int64_t));
    int64_t common = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t pair[2] = {a[i], b[i]};
        for (int t = 0; t < 2; t++) {
            seen[pair[t]] += 1;
            if (seen[pair[t]] == 2) common++;
        }
        out[i] = common;
    }
    free(seen);
    return out;
}

int main(void) {
    static int64_t a[N], b[N];
    for (int64_t i = 0; i < N; i++) {
        a[i] = i + 1;
        b[i] = i + 1;
    }
    for (int64_t i = N - 1; i >= 1; i--) {
        int64_t j = place(i + 1);
        swap(a, i, j);
        int64_t k = place(i + 1);
        swap(b, i, k);
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 40; pass++) {
        for (int t = 0; t < 1000; t++) {
            int64_t i = place(N);
            int64_t j = place(N);
            swap(a, i, j);
            int64_t k = place(N);
            int64_t l = place(N);
            swap(b, k, l);
        }
        int64_t *out = find_the_prefix_common_array(a, b, N);
        int64_t total = 0;
        for (int64_t i = 0; i < N; i++) total += out[i];
        free(out);
        check = (check * 1009 + total + pass) % 1000000007;
    }
    printf("40 passes over two permutations of 500000: checksum %lld\n", (long long)check);
    return 0;
}
