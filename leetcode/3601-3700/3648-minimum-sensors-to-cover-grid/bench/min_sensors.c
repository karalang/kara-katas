/*
 * Bench for LeetCode #3648: the star arm's
 * closed form -- ceil(n / (2k + 1)) *
 * ceil(m / (2k + 1)) by ceiling division --
 * answering 4000000 queries. Queries come
 * from the LCG seeded 3648 (state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536): three draws a query give
 * n and m in 1..1000 and k in 0..1000, the
 * full constraint box, so both ceiling
 * divisions do real work on every query and
 * the serial LCG dependency keeps the loop
 * from vectorizing away. The sink folds
 * every answer as check = (check * 131 +
 * ans) % 1000000007 and prints "4000000
 * cases: checksum N".
 *
 */

#include <stdio.h>
#include <stdint.h>

typedef int64_t i64;

static i64 ceil_div(i64 a, i64 b) {
    return (a + b - 1) / b;
}

static i64 min_sensors(i64 n, i64 m, i64 k) {
    i64 width = 2 * k + 1;
    return ceil_div(n, width)
        * ceil_div(m, width);
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3648;
    i64 check = 0;
    for (i64 i = 0; i < 4000000; i++) {
        i64 n = 1 + next_random(&seed) % 1000;
        i64 m = 1 + next_random(&seed) % 1000;
        i64 k = next_random(&seed) % 1001;
        check = (check * 131
            + min_sensors(n, m, k)) % 1000000007;
    }
    printf("4000000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
