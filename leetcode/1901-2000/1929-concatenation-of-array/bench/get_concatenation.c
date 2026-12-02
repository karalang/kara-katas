// LeetCode #1929: Concatenation of Array -- bench: the ★ arm over 20 lists of
// 1000 numbers built once, 1000000 calls

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t *get_concatenation(const int64_t *nums, int64_t n) {
    int64_t *ans = malloc(sizeof(int64_t) * (size_t)(2 * n));
    memcpy(ans, nums, sizeof(int64_t) * (size_t)n);
    memcpy(ans + n, nums, sizeof(int64_t) * (size_t)n);
    return ans;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t lists[20][1000];

int main(void) {
    int64_t seed = 1929;
    for (int k = 0; k < 20; k++)
        for (int j = 0; j < 1000; j++) lists[k][j] = 1 + next_random(&seed) % 1000;
    int64_t check = 0;
    for (int64_t i = 0; i < 1000000; i++) {
        int64_t *ans = get_concatenation(lists[(check + i) % 20], 1000);
        check = (check * 31 + ans[(check + 7 * i) % 2000]) % 1000000007;
        free(ans);
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
