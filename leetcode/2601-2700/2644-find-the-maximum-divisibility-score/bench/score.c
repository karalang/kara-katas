// LeetCode #2644: Find the Maximum Divisibility Score -- the ★ arm in C,
// benched: each divisor's score counted over the numbers, a divisor kept
// when its score is larger, or equal and the divisor smaller, and the
// same workload as score.kara.

#include <stdint.h>
#include <stdio.h>

#define N 1000

static int64_t seed = 2644;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t number(void) {
    int64_t hi = next_random();
    return (hi * 32768 + next_random()) % 1000000000 + 1;
}

static int64_t nums[N], divisors[N];

static int64_t max_div_score(void) {
    int64_t best_d = divisors[0], best = -1;
    for (int i = 0; i < N; i++) {
        int64_t d = divisors[i], score = 0;
        for (int j = 0; j < N; j++)
            if (nums[j] % d == 0) score++;
        if (score > best || (score == best && d < best_d)) {
            best_d = d;
            best = score;
        }
    }
    return best_d;
}

int main(void) {
    for (int i = 0; i < N; i++) nums[i] = number();
    for (int i = 0; i < N; i++) divisors[i] = next_random() % 200 + 2;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int k = 0; k < 10; k++) {
            int64_t i = next_random() % N;
            nums[i] = number();
            int64_t j = next_random() % N;
            divisors[j] = next_random() % 200 + 2;
        }
        check = (check * 1009 + max_div_score() + pass) % 1000000007;
    }
    printf("200 passes over 1000 numbers and 1000 divisors: checksum %lld\n", (long long)check);
    return 0;
}
