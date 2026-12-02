// LeetCode #1920: Build Array from Permutation -- bench: the ★ arm over 20
// permutations of 1000 places built once, 500000 calls
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static int64_t *build_array(const int64_t *nums, int64_t n) {
    int64_t *ans = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) ans[i] = nums[nums[i]];
    return ans;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t *permutation(int64_t *seed, int64_t n) {
    int64_t *p = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) p[i] = i;
    for (int64_t i = n - 1; i >= 1; i--) {
        int64_t j = next_random(seed) % (i + 1);
        int64_t t = p[i]; p[i] = p[j]; p[j] = t;
    }
    return p;
}

int main(void) {
    int64_t seed = 1920;
    int64_t *perms[20];
    for (int k = 0; k < 20; k++) perms[k] = permutation(&seed, 1000);
    int64_t check = 0;
    for (int64_t i = 0; i < 500000; i++) {
        int64_t *ans = build_array(perms[(check + i) % 20], 1000);
        check = (check * 31 + ans[check % 1000] + 1000) % 1000000007;
        free(ans);
    }
    printf("500000 calls: checksum %lld\n", (long long)check);
    for (int k = 0; k < 20; k++) free(perms[k]);
    return 0;
}
