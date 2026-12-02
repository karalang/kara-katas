// LeetCode #2996: Smallest Missing Integer Greater Than Sequential Prefix
// Sum -- the bench twin of missing.kara: the run summed, the numbers
// marked in a table of 51, and the first unmarked one from the sum up.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 100000
#define N 50
#define ROUNDS 100

static int64_t missing_integer(const int64_t *nums, int n) {
    int64_t sum = nums[0];
    int i = 1;
    while (i < n && nums[i] == nums[i - 1] + 1) {
        sum += nums[i];
        i++;
    }
    bool seen[51] = {false};
    for (int j = 0; j < n; j++) seen[nums[j]] = true;
    int64_t x = sum;
    while (x <= 50 && seen[x]) x++;
    return x;
}

static int64_t seed = 2996;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t *nums = cases + (int64_t)c * N;
        int64_t start = 1 + next_random() % 50;
        int64_t len = 1 + next_random() % (51 - start);
        int k = 0;
        for (int64_t v = start; v < start + len; v++) nums[k++] = v;
        while (k < N) nums[k++] = 1 + next_random() % 50;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            check = (check * 31 + missing_integer(cases + (int64_t)c * N, N) + round) % 1000000007;
        }
    }
    printf("%d lists of %d numbers, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(cases);
    return 0;
}
