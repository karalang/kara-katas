// LeetCode #3005: Count Elements With Maximum Frequency -- the bench twin
// of frequency.kara: each value's count in a table of 101, then the
// highest count, and every count that reaches it added up.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 3005;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t max_frequency_elements(const int64_t *nums, int64_t n) {
    int64_t count[101] = {0};
    for (int64_t i = 0; i < n; i++) {
        count[nums[i]]++;
    }
    int64_t top = count[0];
    for (int v = 1; v < 101; v++) {
        if (count[v] > top) {
            top = count[v];
        }
    }
    int64_t total = 0;
    for (int v = 0; v < 101; v++) {
        if (count[v] == top) {
            total += count[v];
        }
    }
    return total;
}

int main(void) {
    const int64_t count = 100000, rounds = 5;
    const int64_t tops[3] = {3, 10, 100};
    int64_t *cases = malloc(sizeof *cases * count * 100);
    for (int64_t c = 0; c < count; c++) {
        int64_t top = tops[next_random() % 3];
        for (int i = 0; i < 100; i++) {
            cases[c * 100 + i] = 1 + next_random() % top;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + max_frequency_elements(cases + c * 100, 100) + round) % 1000000007;
        }
    }
    printf("%lld arrays of 100 values, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(cases);
    return 0;
}
