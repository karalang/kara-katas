// LeetCode #3345 -- the bench in C, the ★ arm: counting up from `n`,
// each number's digits peeled off with `% 10` and `/ 10` and multiplied,
// and the first whose product `t` divides is the answer.
#include <stdint.h>
#include <stdio.h>

static int64_t digit_product(int64_t x) {
    int64_t product = 1;
    int64_t rest = x;
    while (rest > 0) {
        product *= rest % 10;
        rest /= 10;
    }
    return product;
}

static int64_t smallest_number(int64_t n, int64_t t) {
    int64_t x = n;
    while (digit_product(x) % t != 0) x++;
    return x;
}

int main(void) {
    // every n from 1 to 1000000 with every t from 1 to 10
    int64_t total = 0, check = 0;
    for (int64_t n = 1; n <= 1000000; n++) {
        for (int64_t t = 1; t <= 10; t++) {
            int64_t x = smallest_number(n, t);
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    printf("every n to 1000000, every t to 10: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
