#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

/* Each hat's likers and the table of ways in fresh arrays, as the Kara arm
   makes a Vec of each. */
static int32_t number_ways(int32_t **hats, const int64_t *lens, int64_t n) {
    const int64_t modulus = 1000000007;
    int64_t *likers[41];
    int64_t counts[41] = {0};
    for (int h = 0; h <= 40; h++) likers[h] = malloc(sizeof(int64_t) * (size_t)n);
    for (int64_t p = 0; p < n; p++)
        for (int64_t i = 0; i < lens[p]; i++) {
            int32_t h = hats[p][i];
            likers[h][counts[h]++] = p;
        }
    int64_t size = (int64_t)1 << n;
    int64_t *ways = calloc((size_t)size, sizeof(int64_t));
    ways[0] = 1;
    for (int h = 1; h <= 40; h++)
        for (int64_t mask = size - 1; mask >= 0; mask--) {
            if (ways[mask] == 0) continue;
            for (int64_t i = 0; i < counts[h]; i++) {
                int64_t p = likers[h][i];
                if ((mask & ((int64_t)1 << p)) == 0) {
                    int64_t next = mask | ((int64_t)1 << p);
                    ways[next] = (ways[next] + ways[mask]) % modulus;
                }
            }
        }
    int32_t answer = (int32_t)ways[size - 1];
    free(ways);
    for (int h = 0; h <= 40; h++) free(likers[h]);
    return answer;
}

int main(void) {
    int64_t seed = 1434, check = 0;
    for (int c = 0; c < 1000; c++) {
        int32_t *hats[10];
        int64_t lens[10];
        for (int p = 0; p < 10; p++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            int64_t want = 10 + seed / 65536 % 31;
            hats[p] = malloc(sizeof(int32_t) * (size_t)want);
            lens[p] = 0;
            bool taken[41] = {false};
            while (lens[p] < want) {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                int64_t h = 1 + seed / 65536 % 40;
                if (!taken[h]) {
                    taken[h] = true;
                    hats[p][lens[p]++] = (int32_t)h;
                }
            }
        }
        check = (check * 131 + number_ways(hats, lens, 10)) % 1000000007;
        for (int p = 0; p < 10; p++) free(hats[p]);
    }
    printf("1000 cases of 10 people: checksum %lld\n", (long long)check);
    return 0;
}
