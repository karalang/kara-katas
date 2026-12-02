// LeetCode #3129 bench -- the ★ arm: ends[i][j][b] counts the stable
// arrays of i zeros and j ones ending in bit b; a bit put after any
// array is stable unless it makes a run of limit + 1, and those arrays
// are taken away.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t number_of_stable_arrays(int64_t zero, int64_t one, int64_t limit) {
    const int64_t m = 1000000007;
    int64_t w = one + 1;
    int64_t (*ends)[2] = calloc((size_t)((zero + 1) * w), sizeof(int64_t[2]));
#define AT(i, j) ends[(i) * w + (j)]
    for (int64_t i = 1; i <= (zero < limit ? zero : limit); i++) AT(i, 0)[0] = 1;
    for (int64_t j = 1; j <= (one < limit ? one : limit); j++) AT(0, j)[1] = 1;
    for (int64_t i = 1; i <= zero; i++)
        for (int64_t j = 1; j <= one; j++) {
            int64_t zero_end = AT(i - 1, j)[0] + AT(i - 1, j)[1];
            if (i > limit) zero_end -= AT(i - limit - 1, j)[1];
            int64_t one_end = AT(i, j - 1)[0] + AT(i, j - 1)[1];
            if (j > limit) one_end -= AT(i, j - limit - 1)[0];
            AT(i, j)[0] = ((zero_end % m) + m) % m;
            AT(i, j)[1] = ((one_end % m) + m) % m;
        }
    int64_t answer = (AT(zero, one)[0] + AT(zero, one)[1]) % m;
#undef AT
    free(ends);
    return answer;
}

int main(void) {
    int64_t check = 0;
    for (int64_t limit = 1; limit <= 200; limit++) check = (check * 31 + number_of_stable_arrays(200, 200, limit)) % 1000000007;
    printf("200 zeros and 200 ones at limits 1 to 200: checksum %lld\n", (long long)check);
    return 0;
}
