// LeetCode #2544 bench, C: the ★ arm (the digits from the right with
// alternating signs, negated when the count is even) over 1000000
// numbers, 10 passes.
#include <stdint.h>
#include <stdio.h>

#define N 1000000

static int64_t seed = 2544;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int64_t alternate_digit_sum(int64_t n) {
    int64_t total = 0, sign = 1, count = 0;
    while (n > 0) {
        total += sign * (n % 10);
        sign = -sign;
        count++;
        n /= 10;
    }
    return count % 2 == 1 ? total : -total;
}

int main(void) {
    static int64_t numbers[N];
    for (int i = 0; i < N; i++) numbers[i] = wide_random() % 1000000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % N;
        for (int64_t i = 0; i < N; i++) {
            int64_t a = alternate_digit_sum(numbers[(start + i) % N]);
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    printf("10 passes over 1000000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
