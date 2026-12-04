// LeetCode #3343 -- the bench in C, the ★ arm: the digits counted, then
// a table over them from 0 to 9 of the ways to fill `e` even positions
// with digits summing to `s`, each digit's copies split between the
// even and odd positions still free by two binomials from Pascal's
// triangle.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define STRINGS 320
#define LENGTH 80
#define MAXHALF (9 * LENGTH / 2)
#define MAXEVEN ((LENGTH + 1) / 2)

static int64_t count_balanced_permutations(const char *num) {
    int64_t n = (int64_t)strlen(num);
    int64_t count[10] = {0};
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t d = num[i] - '0';
        count[d]++;
        total += d;
    }
    if (total % 2 == 1) return 0;
    int64_t half = total / 2, evens = (n + 1) / 2, odds = n / 2;
    static int64_t choose[LENGTH + 1][LENGTH + 1];
    memset(choose, 0, sizeof choose);
    for (int64_t i = 0; i <= n; i++) {
        choose[i][0] = 1;
        for (int64_t j = 1; j <= i; j++) choose[i][j] = (choose[i - 1][j - 1] + choose[i - 1][j]) % MOD;
    }
    static int64_t ways[MAXEVEN + 1][MAXHALF + 1], next[MAXEVEN + 1][MAXHALF + 1];
    memset(ways, 0, sizeof ways);
    ways[0][0] = 1;
    int64_t placed = 0;
    for (int64_t d = 0; d < 10; d++) {
        int64_t c = count[d];
        memset(next, 0, sizeof next);
        for (int64_t e = 0; e <= evens; e++) {
            int64_t o = placed - e;
            if (o < 0 || o > odds) continue;
            for (int64_t s = 0; s <= half; s++) {
                if (ways[e][s] == 0) continue;
                for (int64_t k = 0; k <= c; k++) {
                    int64_t ne = e + k, no = o + c - k, ns = s + d * k;
                    if (ne > evens || no > odds || ns > half) continue;
                    int64_t spread = choose[evens - e][k] * choose[odds - o][c - k] % MOD;
                    next[ne][ns] = (next[ne][ns] + ways[e][s] * spread) % MOD;
                }
            }
        }
        memcpy(ways, next, sizeof ways);
        placed += c;
    }
    return ways[evens][half];
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 320 strings of 80 digits, the constraints' most, all drawn before
    // any is answered: 79 random digits and a last one that makes the
    // sum even
    int64_t seed = 3343;
    static char strings[STRINGS][LENGTH + 1];
    for (int g = 0; g < STRINGS; g++) {
        int64_t sum = 0;
        for (int i = 0; i < LENGTH - 1; i++) {
            int64_t d = next_random(&seed) % 10;
            sum += d;
            strings[g][i] = (char)('0' + d);
        }
        int64_t last = 2 * (next_random(&seed) % 5) + sum % 2;
        strings[g][LENGTH - 1] = (char)('0' + last);
        strings[g][LENGTH] = 0;
    }
    int64_t total = 0, check = 0;
    for (int g = 0; g < STRINGS; g++) {
        int64_t ways = count_balanced_permutations(strings[g]);
        total += ways;
        check = (check * 31 + ways) % 1000000007;
    }
    printf("%d strings of 80 digits: sum %lld, checksum %lld\n", STRINGS, (long long)total, (long long)check);
    return 0;
}
