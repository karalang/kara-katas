// LeetCode #2945: Find Maximum Non-decreasing Array Length -- C mirror of
// merge.kara (★): prefix sums, the candidate piece ends kept in a deque
// (a ring of indices) with rising reach, the front advanced while the
// next one still fits.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t find_maximum_length(const int64_t *nums, int64_t n) {
    int64_t *pre = malloc(sizeof(int64_t) * (n + 1));
    int64_t *count = malloc(sizeof(int64_t) * (n + 1));
    int64_t *reach = malloc(sizeof(int64_t) * (n + 1));
    int64_t *deque = malloc(sizeof(int64_t) * (n + 1));
    pre[0] = 0; count[0] = 0; reach[0] = 0;
    for (int64_t i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
    int64_t head = 0, tail = 0;
    deque[tail++] = 0;
    for (int64_t i = 1; i <= n; i++) {
        while (tail - head > 1 && reach[deque[head + 1]] <= pre[i]) head++;
        int64_t j = deque[head];
        count[i] = count[j] + 1;
        reach[i] = 2 * pre[i] - pre[j];
        while (tail > head && reach[deque[tail - 1]] >= reach[i]) tail--;
        deque[tail++] = i;
    }
    int64_t answer = count[n];
    free(pre); free(count); free(reach); free(deque);
    return answer;
}

static int64_t seed = 2945;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 50, rounds = 4, n = 100000;
    int64_t *nums = malloc(sizeof(int64_t) * n * count);
    for (int64_t k = 0; k < n * count; k++) nums[k] = 1 + next_random() % 100000;
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + find_maximum_length(nums + n * c, n) + round) % 1000000007;
    printf("%lld arrays of 100000 numbers, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(nums);
    return 0;
}
