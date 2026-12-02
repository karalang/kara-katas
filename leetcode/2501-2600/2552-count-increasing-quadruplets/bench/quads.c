// LeetCode #2552 bench, C: the ★ arm (a count of triples ending at each
// j, closed by each new index above it in value) over 3 permutations of
// 4000 values, 3 passes.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define PERMS 3
#define LEN 4000

static int64_t seed = 2552;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void permutation(int64_t *p, int64_t n) {
    for (int64_t i = 0; i < n; i++) p[i] = i + 1;
    for (int64_t i = n - 1; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        int64_t t = p[i];
        p[i] = p[j];
        p[j] = t;
    }
}

static int64_t count_quadruplets(const int64_t *nums, int64_t n) {
    static int64_t ways[LEN];
    memset(ways, 0, sizeof(int64_t) * n);
    int64_t total = 0;
    for (int64_t k = 0; k < n; k++) {
        int64_t smaller = 0;
        for (int64_t j = 0; j < k; j++) {
            if (nums[j] < nums[k]) {
                smaller++;
                total += ways[j];
            } else {
                ways[j] += smaller;
            }
        }
    }
    return total;
}

int main(void) {
    static int64_t perms[PERMS][LEN];
    for (int a = 0; a < PERMS; a++) permutation(perms[a], LEN);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 3; pass++) {
        int64_t start = check % PERMS;
        for (int64_t i = 0; i < PERMS; i++) {
            int64_t a = count_quadruplets(perms[(start + i) % PERMS], LEN);
            check = (check * 31 + a % 1000000007 + pass) % 1000000007;
        }
    }
    printf("3 passes over 3 permutations of 4000 values: checksum %lld\n", (long long)check);
    return 0;
}
