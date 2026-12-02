// LeetCode #1925: Count Square Sum Triples -- bench: the ★ arm, 3000 calls,
// each `n` from 200 to 250 drawn from the checksum so far
#include <stdio.h>
#include <stdint.h>
#include <math.h>

// C has no integer square root: the double root, corrected by a step
static int64_t isqrt(int64_t x) {
    int64_t r = (int64_t)sqrt((double)x);
    while (r * r > x) r--;
    while ((r + 1) * (r + 1) <= x) r++;
    return r;
}

static int64_t count_triples(int64_t n) {
    int64_t count = 0;
    for (int64_t a = 1; a <= n; a++) {
        for (int64_t b = 1; b <= n; b++) {
            int64_t sum = a * a + b * b;
            int64_t c = isqrt(sum);
            if (c <= n && c * c == sum) count++;
        }
    }
    return count;
}

int main(void) {
    int64_t check = 0;
    for (int64_t i = 0; i < 3000; i++) {
        int64_t n = 200 + (check + i) % 51;
        check = (check * 31 + count_triples(n)) % 1000000007;
    }
    printf("3000 calls: checksum %lld\n", (long long)check);
    return 0;
}
