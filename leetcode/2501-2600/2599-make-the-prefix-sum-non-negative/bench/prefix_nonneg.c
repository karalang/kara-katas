// LeetCode #2599: Make the Prefix Sum Non-negative
// -- the star arm in C, benched: the same scan and the
// same workload as prefix_nonneg.kara, the min-heap of
// negatives written out by hand.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void heap_push(int64_t *heap, int64_t *size, int64_t x) {
    int64_t i = (*size)++;
    heap[i] = x;
    while (i > 0) {
        int64_t parent = (i - 1) / 2;
        if (heap[parent] <= heap[i]) break;
        int64_t tmp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = tmp;
        i = parent;
    }
}

static int64_t heap_pop(int64_t *heap, int64_t *size) {
    int64_t top = heap[0];
    heap[0] = heap[--(*size)];
    int64_t i = 0;
    for (;;) {
        int64_t left = 2 * i + 1;
        int64_t right = left + 1;
        int64_t smallest = i;
        if (left < *size && heap[left] < heap[smallest]) smallest = left;
        if (right < *size && heap[right] < heap[smallest]) smallest = right;
        if (smallest == i) break;
        int64_t tmp = heap[i];
        heap[i] = heap[smallest];
        heap[smallest] = tmp;
        i = smallest;
    }
    return top;
}

static int64_t make_pref_sum_non_negative(const int64_t *nums, int64_t n) {
    int64_t *negatives = malloc(n * sizeof *negatives);
    int64_t size = 0;
    int64_t sum = 0;
    int64_t ops = 0;
    for (int64_t i = 0; i < n; i++) {
        sum += nums[i];
        if (nums[i] < 0) heap_push(negatives, &size, nums[i]);
        while (sum < 0) {
            sum -= heap_pop(negatives, &size);
            ops++;
        }
    }
    free(negatives);
    return ops;
}

static int64_t seed = 2599;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    return (next_random() * 32768 + next_random()) * 32768
        + next_random();
}

int main(void) {
    static int64_t nums[100000];
    int64_t check = 0;
    for (int c = 0; c < 10; c++) {
        for (;;) {
            int64_t total = 0;
            for (int i = 0; i < 100000; i++) {
                nums[i] = wide_random() % 2000000001 - 1000000000;
                total += nums[i];
            }
            if (total >= 0) break;
        }
        int64_t got = make_pref_sum_non_negative(nums, 100000);
        check = (check * 131 + got) % 1000000007;
    }
    printf("10 random cases of 100000 numbers: checksum %lld\n",
           (long long)check);
    return 0;
}
