// LeetCode #1946 bench: ten strings of 10^5 random digits and ten random
// `change` lists built once, then 300 calls of the ★ arm, each on the
// string and list the checksum so far picks, its answer folded in.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 100000

// one pass: the substring opens at the first digit `change` raises and
// closes for good at the first one after it that `change` lowers; the
// answer is a fresh buffer the caller frees
static char *maximum_number(const char *num, size_t n, const int64_t *change) {
    char *out = malloc(n + 1);
    int opened = 0, closed = 0;
    for (size_t i = 0; i < n; i++) {
        int64_t d = num[i] - '0';
        int64_t to = change[d];
        if (!opened && to > d) {
            opened = 1;
        } else if (opened && to < d) {
            closed = 1;
        }
        out[i] = (opened && !closed) ? (char)('0' + to) : num[i];
    }
    out[n] = 0;
    return out;
}

static int64_t seed = 1946;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static char nums[10][N + 1];
    int64_t changes[10][10];
    for (int k = 0; k < 10; k++) {
        for (int i = 0; i < N; i++) nums[k][i] = (char)('0' + next_random() % 10);
        nums[k][N] = 0;
        for (int d = 0; d < 10; d++) changes[k][d] = next_random() % 10;
    }
    int64_t check = 0;
    for (int c = 0; c < 300; c++) {
        char *got = maximum_number(nums[check % 10], N, changes[check / 10 % 10]);
        for (size_t i = 0; i < N; i++) check = (check * 31 + (got[i] - '0') + 1) % 1000000007;
        free(got);
    }
    printf("300 calls: checksum %lld\n", (long long)check);
    return 0;
}
