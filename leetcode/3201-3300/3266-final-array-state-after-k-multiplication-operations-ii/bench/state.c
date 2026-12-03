// LeetCode #3266 -- the bench, in C: the same two phases as state.kara,
// a binary min-heap of (value, index) while the smallest times the
// multiplier stays within the largest starting value, then the k left
// shared round-robin over the sorted values, with fast powers mod
// 10^9 + 7.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL

typedef struct {
    long long v;
    long long i;
} Pair;

static int less(Pair a, Pair b) {
    return a.v < b.v || (a.v == b.v && a.i < b.i);
}

static void push(Pair *heap, int *size, Pair p) {
    int at = (*size)++;
    heap[at] = p;
    while (at > 0) {
        int up = (at - 1) / 2;
        if (!less(heap[at], heap[up])) break;
        Pair t = heap[at];
        heap[at] = heap[up];
        heap[up] = t;
        at = up;
    }
}

static void pop(Pair *heap, int *size) {
    heap[0] = heap[--(*size)];
    int at = 0;
    for (;;) {
        int l = 2 * at + 1, r = l + 1, best = at;
        if (l < *size && less(heap[l], heap[best])) best = l;
        if (r < *size && less(heap[r], heap[best])) best = r;
        if (best == at) break;
        Pair t = heap[at];
        heap[at] = heap[best];
        heap[best] = t;
        at = best;
    }
}

static int compare(const void *a, const void *b) {
    Pair x = *(const Pair *)a, y = *(const Pair *)b;
    return less(x, y) ? -1 : less(y, x) ? 1 : 0;
}

static long long power(long long base, long long exponent) {
    long long result = 1, b = base % MOD, e = exponent;
    while (e > 0) {
        if (e % 2 == 1) result = result * b % MOD;
        b = b * b % MOD;
        e /= 2;
    }
    return result;
}

static long long *get_final_state(const long long *nums, int n, long long k, long long multiplier) {
    long long *state = malloc(n * sizeof(long long));
    if (multiplier == 1) {
        memcpy(state, nums, n * sizeof(long long));
        return state;
    }
    long long top = nums[0];
    for (int i = 1; i < n; i++)
        if (nums[i] > top) top = nums[i];
    Pair *queue = malloc(n * sizeof(Pair));
    int size = 0;
    for (int i = 0; i < n; i++) push(queue, &size, (Pair){nums[i], i});
    long long left = k;
    while (left > 0) {
        Pair p = queue[0];
        if (p.v * multiplier > top) break;
        pop(queue, &size);
        push(queue, &size, (Pair){p.v * multiplier, p.i});
        left--;
    }
    qsort(queue, size, sizeof(Pair), compare);
    for (int rank = 0; rank < n; rank++) {
        long long times = left / n + (rank < left % n ? 1 : 0);
        state[queue[rank].i] = queue[rank].v % MOD * power(multiplier, times) % MOD;
    }
    free(queue);
    return state;
}

static long long seed = 3266;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 100 arrays of 5000 values from 1 to 10^9, spread over every order of
    // magnitude so that the first phase runs long, each with k = 10^9 and
    // a multiplier of 2 or 3, all drawn before any is answered
    enum { CASES = 100, N = 5000 };
    long long *nums[CASES];
    long long multipliers[CASES];
    for (int c = 0; c < CASES; c++) {
        nums[c] = malloc(N * sizeof(long long));
        for (int j = 0; j < N; j++) {
            long long a = next_random();
            long long b = next_random();
            long long digits = 1 + next_random() % 9;
            long long bound = 1;
            for (long long d = 0; d < digits; d++) bound *= 10;
            nums[c][j] = 1 + (a * 32768 + b) % bound;
        }
        multipliers[c] = 2 + next_random() % 2;
    }
    long long total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        long long *state = get_final_state(nums[c], N, 1000000000, multipliers[c]);
        for (int j = 0; j < N; j++) {
            total += state[j];
            check = (check * 31 + state[j]) % 1000000007;
        }
        free(state);
    }
    printf("100 arrays of 5000 values, k = 10^9: value sum %lld, checksum %lld\n", total, check);
    for (int c = 0; c < CASES; c++) free(nums[c]);
    return 0;
}
