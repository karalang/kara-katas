// LeetCode #3048 -- the bench twin of mark.kara in C.
#include <stdint.h>
#include <stdio.h>

#define COUNT 1000
#define N 200
#define M 2000
#define ROUNDS 10

static int64_t nums[COUNT][N], change[COUNT][M];

static int can_mark_by(const int64_t *nums, const int64_t *change_indices, int s) {
    int last[N];
    for (int i = 0; i < N; i++) last[i] = -1;
    for (int t = 0; t < s; t++) last[change_indices[t] - 1] = t;
    for (int i = 0; i < N; i++)
        if (last[i] < 0) return 0;
    int64_t free = 0;
    for (int t = 0; t < s; t++) {
        int64_t i = change_indices[t] - 1;
        if (last[i] == t) {
            if (free < nums[i]) return 0;
            free -= nums[i];
        } else {
            free++;
        }
    }
    return 1;
}

static int64_t earliest_second_to_mark_indices(const int64_t *nums, const int64_t *change_indices) {
    int lo = 1, hi = M + 1;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (can_mark_by(nums, change_indices, mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo > M ? -1 : lo;
}

static int64_t seed = 3048;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) nums[c][i] = next_random() % 6;
        for (int s = 0; s < M; s++) change[c][s] = 1 + next_random() % N;
    }
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + earliest_second_to_mark_indices(nums[c], change[c]) + 1 + round) % 1000000007;
    printf("%d cases of %d indices and %d seconds, %d rounds: checksum %lld\n", COUNT, N, M, ROUNDS, (long long)check);
    return 0;
}
