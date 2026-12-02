// LeetCode #1927: Sum Game -- bench: the ★ arm over 20 strings of 10^5
// characters built once, 1000 calls
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int sum_game(const char *num, int64_t n) {
    int64_t half = n / 2;
    int64_t sum[2] = {0, 0}, marks[2] = {0, 0};
    for (int64_t i = 0; i < n; i++) {
        int side = i < half ? 0 : 1;
        if (num[i] == '?') marks[side]++;
        else sum[side] += num[i] - '0';
    }
    return (marks[0] + marks[1]) % 2 == 1 || 2 * (sum[0] - sum[1]) != 9 * (marks[1] - marks[0]);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1927;
    char *games[20];
    for (int t = 0; t < 20; t++) {
        games[t] = malloc(100001);
        for (int i = 0; i < 100000; i++) {
            int64_t x = next_random(&seed) % 15;
            games[t][i] = x < 5 ? '?' : (char)('0' + (x - 5));
        }
        games[t][100000] = 0;
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 1000; i++) {
        int wins = sum_game(games[(check + i) % 20], 100000);
        check = (check * 31 + (wins ? 1 : 2)) % 1000000007;
    }
    printf("1000 calls: checksum %lld\n", (long long)check);
    for (int t = 0; t < 20; t++) free(games[t]);
    return 0;
}
