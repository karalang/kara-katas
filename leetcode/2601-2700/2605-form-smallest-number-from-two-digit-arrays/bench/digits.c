// LeetCode #2605: Form Smallest Number From Two Digit Arrays -- the ★
// arm in C, benched: the same masks and the same workload as digits.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t mask_of(const int64_t *digits, int n) {
    int64_t mask = 0;
    for (int i = 0; i < n; i++) mask |= (int64_t)1 << digits[i];
    return mask;
}

static int64_t lowest_digit(int64_t mask) {
    int64_t d = 1;
    while (((mask >> d) & 1) == 0) d++;
    return d;
}

static int64_t min_number(const int64_t *a1, int n1, const int64_t *a2, int n2) {
    int64_t a = mask_of(a1, n1), b = mask_of(a2, n2);
    if (a & b) return lowest_digit(a & b);
    int64_t x = lowest_digit(a), y = lowest_digit(b);
    return x < y ? x * 10 + y : y * 10 + x;
}

static int64_t seed = 2605;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t pool[4096][9];
static int len[4096];

int main(void) {
    for (int k = 0; k < 4096; k++) {
        int n = 0;
        for (int64_t d = 1; d < 10; d++) {
            if (next_random() % 3 == 0) {
                int at = (int)(next_random() % (n + 1));
                for (int t = n; t > at; t--) pool[k][t] = pool[k][t - 1];
                pool[k][at] = d;
                n++;
            }
        }
        if (n == 0) pool[k][n++] = next_random() % 9 + 1;
        len[k] = n;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10000000; pass++) {
        int64_t i = next_random() % 4096;
        int64_t j = next_random() % 4096;
        check = (check * 31 + min_number(pool[i], len[i], pool[j], len[j]) + pass) % 1000000007;
    }
    printf("10000000 passes over 4096 digit lists: checksum %lld\n", (long long)check);
    return 0;
}
