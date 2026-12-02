/* LeetCode #2578: Split With Minimum Sum -- the ★ arm's sorted digits
 * dealt out in turn, benched; mirrors split.kara. The digits go into a
 * growable array on the heap, as the other languages' vectors do, and
 * are sorted with qsort. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t split_num(int64_t num) {
    size_t len = 0, cap = 4;
    int64_t *digits = malloc(cap * sizeof(int64_t));
    for (int64_t rest = num; rest > 0; rest /= 10) {
        if (len == cap) digits = realloc(digits, (cap *= 2) * sizeof(int64_t));
        digits[len++] = rest % 10;
    }
    qsort(digits, len, sizeof(int64_t), cmp);
    int64_t first = 0, second = 0;
    for (size_t i = 0; i < len; i++) {
        if (i % 2 == 0) first = first * 10 + digits[i];
        else second = second * 10 + digits[i];
    }
    free(digits);
    return first + second;
}

static int64_t seed = 2578;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t check = 0;
    for (int k = 0; k < 2000000; k++) {
        int64_t hi = next_random();
        int64_t num = (hi * 32768 + next_random()) % 999999991 + 10;
        check = (check * 31 + split_num(num)) % 1000000007;
    }
    printf("2000000 numbers to 10^9: checksum %lld\n", (long long)check);
    return 0;
}
