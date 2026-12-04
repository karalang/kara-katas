// LeetCode #3064 -- the bench, in C, the same as number.kara: one
// question per bit, 2^i for i from 0 to 29; the answer is 1 exactly when
// n has bit i.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// the judge's side: the hidden number, a count of the questions, and
// whether any asked outside [0, 2^30 - 1]
typedef struct {
    int32_t n;
    int64_t calls;
    bool out_of_range;
} Problem;

static int32_t common_set_bits(Problem *problem, int32_t num) {
    problem->calls++;
    if (num < 0 || num > (1 << 30) - 1) {
        problem->out_of_range = true;
    }
    return __builtin_popcount((uint32_t)(problem->n & num));
}

static int32_t find_number(Problem *problem) {
    int32_t n = 0;
    for (int i = 0; i < 30; i++) {
        if (common_set_bits(problem, 1 << i) == 1) {
            n |= 1 << i;
        }
    }
    return n;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    // 700000 hidden numbers from 1 to 2^30 - 1, all drawn before any is
    // found, each with a judge of its own
    seed = 3064;
    int32_t *numbers = malloc(700000 * sizeof(int32_t));
    for (int i = 0; i < 700000; i++) {
        int64_t high = next_random();
        int64_t low = next_random();
        numbers[i] = (int32_t)(1 + (high * 32768 + low) % 1073741823);
    }
    int64_t total = 0, check = 0, asked = 0;
    for (int i = 0; i < 700000; i++) {
        Problem problem = {numbers[i], 0, false};
        int64_t found = find_number(&problem);
        asked += problem.calls;
        total += found;
        check = (check * 31 + found) % 1000000007;
    }
    printf("700000 numbers, %lld questions: sum %lld, checksum %lld\n", (long long)asked, (long long)total, (long long)check);
    free(numbers);
    return 0;
}
