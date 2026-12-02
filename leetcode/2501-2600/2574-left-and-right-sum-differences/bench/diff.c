/* LeetCode #2574: Left and Right Sum Differences -- the ★ arm's one walk
 * against the total, benched; mirrors diff.kara. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define COUNT 100
#define N 2000

static int64_t seed = 2574;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

/* a fresh array of the n differences, as the other languages return */
static int64_t *left_right_difference(const int64_t *nums, int n) {
    int64_t total = 0;
    for (int i = 0; i < n; i++) total += nums[i];
    int64_t *answer = malloc(sizeof(int64_t) * n);
    int64_t left = 0;
    for (int i = 0; i < n; i++) {
        int64_t right = total - left - nums[i];
        answer[i] = llabs(left - right);
        left += nums[i];
    }
    return answer;
}

int main(void) {
    static int64_t arrays[COUNT][N];
    for (int a = 0; a < COUNT; a++)
        for (int i = 0; i < N; i++) arrays[a][i] = next_random() % 30000 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 300; pass++) {
        for (int a = 0; a < COUNT; a++) {
            int64_t at = next_random() % N;
            arrays[a][at] = next_random() % 30000 + 1;
        }
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++) {
            int64_t *answer = left_right_difference(arrays[(start + i) % COUNT], N);
            int64_t sum = 0;
            for (int j = 0; j < N; j++) sum += answer[j];
            free(answer);
            check = (check * 31 + sum % MOD + pass) % MOD;
        }
    }
    printf("300 passes over 100 arrays of 2000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
