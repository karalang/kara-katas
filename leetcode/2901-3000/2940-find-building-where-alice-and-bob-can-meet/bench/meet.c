// LeetCode #2940 bench -- mirror of meet.kara: queries that must look
// right of `r` wait there; the buildings are walked from the right with a
// stack of the ones nothing nearer is as tall as, and a binary search
// finds the nearest taller one.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 50000
#define Q 50000

// waiting queries bucketed by `r` as linked lists
static int64_t head[N], next_[Q], needed_[Q];
static int64_t stack_[N];

static void leftmost_building_queries(const int64_t *heights, int64_t n, const int64_t *queries, int64_t q, int64_t *answer) {
    for (int64_t i = 0; i < n; i++) head[i] = -1;
    for (int64_t k = 0; k < q; k++) {
        int64_t a = queries[2 * k], b = queries[2 * k + 1];
        int64_t l = a < b ? a : b, r = a < b ? b : a;
        answer[k] = -1;
        if (l == r || heights[l] < heights[r]) {
            answer[k] = r;
        } else {
            needed_[k] = heights[l];
            next_[k] = head[r];
            head[r] = k;
        }
    }
    int64_t top = 0;
    for (int64_t r = n - 1; r >= 0; r--) {
        for (int64_t k = head[r]; k >= 0; k = next_[k]) {
            int64_t lo = 0, hi = top;
            while (lo < hi) {
                int64_t mid = (lo + hi) / 2;
                if (heights[stack_[mid]] > needed_[k])
                    lo = mid + 1;
                else
                    hi = mid;
            }
            if (lo > 0) answer[k] = stack_[lo - 1];
        }
        while (top > 0 && heights[stack_[top - 1]] <= heights[r]) top--;
        stack_[top++] = r;
    }
}

static int64_t seed = 2940;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int count = 10, rounds = 8;
    int64_t *heights = malloc(sizeof(int64_t) * count * N);
    int64_t *queries = malloc(sizeof(int64_t) * count * Q * 2);
    int64_t *answer = malloc(sizeof(int64_t) * Q);
    for (int c = 0; c < count; c++) {
        for (int i = 0; i < N; i++) {
            int64_t a = next_random();
            int64_t b = next_random();
            heights[(int64_t)c * N + i] = 1 + (a * 32768 + b) % 1000000000;
        }
        for (int k = 0; k < Q; k++) {
            int64_t x = next_random() % N;
            int64_t y = next_random() % N;
            queries[((int64_t)c * Q + k) * 2] = x;
            queries[((int64_t)c * Q + k) * 2 + 1] = y;
        }
    }
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++) {
            leftmost_building_queries(heights + (int64_t)c * N, N, queries + (int64_t)c * Q * 2, Q, answer);
            for (int k = 0; k < Q; k++) check = (check * 31 + answer[k] + 2 + round) % 1000000007;
        }
    printf("%d cases of 50000, %d rounds: checksum %lld\n", count, rounds, (long long)check);
    free(heights);
    free(queries);
    free(answer);
    return 0;
}
