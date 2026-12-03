// LeetCode #3264 -- the operations as stated: k times, scan for the
// smallest value, the first one on a tie, and multiply it. O(n k)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 80000
#define LEN 100

static int64_t seed = 3264;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// a fresh copy of nums, operated on and returned
static int64_t *get_final_state(const int64_t *nums, int64_t n, int64_t k, int64_t multiplier) {
    int64_t *state = malloc(sizeof(int64_t) * n);
    memcpy(state, nums, sizeof(int64_t) * n);
    for (int64_t step = 0; step < k; step++) {
        int64_t smallest = 0;
        for (int64_t i = 1; i < n; i++)
            if (state[i] < state[smallest]) smallest = i;
        state[smallest] *= multiplier;
    }
    return state;
}

int main(void) {
    // 80000 arrays of 100 values from 1 to 100, the constraints' most,
    // each with k = 10 and a multiplier from 1 to 5, all drawn before any
    // is answered
    int64_t **arrays = malloc(sizeof(int64_t *) * CASES);
    int64_t *multipliers = malloc(sizeof(int64_t) * CASES);
    for (int c = 0; c < CASES; c++) {
        arrays[c] = malloc(sizeof(int64_t) * LEN);
        for (int i = 0; i < LEN; i++) arrays[c][i] = 1 + next_random() % 100;
        multipliers[c] = 1 + next_random() % 5;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t *state = get_final_state(arrays[c], LEN, 10, multipliers[c]);
        for (int i = 0; i < LEN; i++) {
            total += state[i];
            check = (check * 31 + state[i]) % 1000000007;
        }
        free(state);
    }
    for (int c = 0; c < CASES; c++) free(arrays[c]);
    free(arrays);
    free(multipliers);
    printf("80000 arrays of 100 values, k = 10: value sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
