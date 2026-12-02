// LeetCode #3049 -- the bench twin of mark.kara in C, the min-heap an
// array sifted by hand.
#include <stdint.h>
#include <stdio.h>

#define COUNT 200
#define N 1000
#define M 5000
#define ROUNDS 5

static int64_t nums[COUNT][N], change[COUNT][M];
static int64_t heap[N + 1];
static int heap_len;

static void heap_push(int64_t x) {
    int at = heap_len++;
    heap[at] = x;
    while (at > 0 && heap[(at - 1) / 2] > heap[at]) {
        int64_t t = heap[at];
        heap[at] = heap[(at - 1) / 2];
        heap[(at - 1) / 2] = t;
        at = (at - 1) / 2;
    }
}

static void heap_pop(void) {
    heap[0] = heap[--heap_len];
    int at = 0;
    for (;;) {
        int l = 2 * at + 1, r = l + 1, small = at;
        if (l < heap_len && heap[l] < heap[small]) small = l;
        if (r < heap_len && heap[r] < heap[small]) small = r;
        if (small == at) break;
        int64_t t = heap[at];
        heap[at] = heap[small];
        heap[small] = t;
        at = small;
    }
}

static int can_mark_by(const int64_t *nums, const int64_t *ci, const int64_t *first, int s) {
    heap_len = 0;
    int64_t free = 0;
    for (int t = s - 1; t >= 0; t--) {
        int64_t i = ci[t] - 1;
        if (nums[i] > 1 && first[i] == t) {
            heap_push(nums[i]);
            if (free > 0) free--;
            else {
                heap_pop();
                free++;
            }
        } else {
            free++;
        }
    }
    int64_t cost = N;
    for (int i = 0; i < N; i++) cost += nums[i];
    for (int k = 0; k < heap_len; k++) cost -= heap[k] - 1;
    return cost <= s;
}

static int64_t earliest_second_to_mark_indices(const int64_t *nums, const int64_t *ci) {
    int64_t first[N];
    for (int i = 0; i < N; i++) first[i] = -1;
    for (int t = 0; t < M; t++)
        if (first[ci[t] - 1] < 0) first[ci[t] - 1] = t;
    int lo = 1, hi = M + 1;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (can_mark_by(nums, ci, first, mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo > M ? -1 : lo;
}

static int64_t seed = 3049;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) {
            int64_t high = next_random();
            nums[c][i] = high * 30000 + next_random();
        }
        for (int s = 0; s < M; s++) change[c][s] = 1 + next_random() % N;
    }
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + earliest_second_to_mark_indices(nums[c], change[c]) + 1 + round) % 1000000007;
    printf("%d cases of %d indices and %d seconds, %d rounds: checksum %lld\n", COUNT, N, M, ROUNDS, (long long)check);
    return 0;
}
