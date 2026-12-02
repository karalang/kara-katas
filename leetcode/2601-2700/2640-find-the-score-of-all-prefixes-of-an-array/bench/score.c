// LeetCode #2640: Find the Score of All Prefixes of an Array -- the ★ arm
// in C, benched: one walk keeping the largest number so far and the score
// so far, and the same workload as score.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static int64_t seed = 2640;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

static int64_t *find_prefix_score(const int64_t *nums, int64_t n) {
    int64_t *answer = malloc(n * sizeof(int64_t));
    int64_t largest = 0, score = 0;
    for (int64_t i = 0; i < n; i++) {
        if (nums[i] > largest) largest = nums[i];
        score += nums[i] + largest;
        answer[i] = score;
    }
    return answer;
}

int main(void) {
    static int64_t nums[N];
    for (int64_t i = 0; i < N; i++) nums[i] = wide() % 1000000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 3000; pass++) {
        for (int k = 0; k < 100; k++) {
            int64_t at = wide() % N;
            nums[at] = wide() % 1000000 + 1;
        }
        int64_t *answer = find_prefix_score(nums, N);
        int64_t total = 0;
        for (int64_t i = 0; i < N; i++) total += answer[i];
        free(answer);
        check = (check * 31 + total % 1000000007 + pass) % 1000000007;
    }
    printf("3000 passes over 100000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
