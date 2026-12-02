// LeetCode #3080 bench -- the ★ arm: the places sorted by (value,
// place), and a cursor through that order skipping places marked.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static const long long *sort_nums;

static int by_value_then_place(const void *a, const void *b) {
    long long i = *(const long long *)a, j = *(const long long *)b;
    if (sort_nums[i] != sort_nums[j]) return sort_nums[i] < sort_nums[j] ? -1 : 1;
    return (i > j) - (i < j);
}

static void unmarked_sum_array(const long long *nums, int n, const long long *queries, int m, long long *answer,
                               long long *order, char *marked) {
    for (int i = 0; i < n; i++) order[i] = i;
    sort_nums = nums;
    qsort(order, n, sizeof(long long), by_value_then_place);
    memset(marked, 0, n);
    long long left = 0;
    for (int i = 0; i < n; i++) left += nums[i];
    int cursor = 0;
    for (int q = 0; q < m; q++) {
        long long index = queries[2 * q], more = queries[2 * q + 1];
        if (!marked[index]) {
            marked[index] = 1;
            left -= nums[index];
        }
        while (more > 0 && cursor < n) {
            long long i = order[cursor++];
            if (!marked[i]) {
                marked[i] = 1;
                left -= nums[i];
                more--;
            }
        }
        answer[q] = left;
    }
}

int main(void) {
    int count = 10, size = 100000, rounds = 2;
    long long seed = 3080;
    long long *nums = malloc(sizeof(long long) * count * size);
    long long *queries = malloc(sizeof(long long) * count * size * 2);
    long long *answer = malloc(sizeof(long long) * size);
    long long *order = malloc(sizeof(long long) * size);
    char *marked = malloc(size);
    for (int c = 0; c < count; c++) {
        for (int i = 0; i < size; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            nums[(long long)c * size + i] = 1 + (hi * 32768 + lo) % 100000;
        }
        for (int i = 0; i < size; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            queries[((long long)c * size + i) * 2] = (hi * 32768 + lo) % size;
            queries[((long long)c * size + i) * 2 + 1] = next_random(&seed) % 3;
        }
    }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++) {
            unmarked_sum_array(nums + (long long)c * size, size, queries + (long long)c * size * 2, size, answer, order, marked);
            for (int q = 0; q < size; q++) check = (check * 31 + answer[q] + round) % 1000000007;
        }
    printf("%d cases of %d values and queries, %d rounds: checksum %lld\n", count, size, rounds, check);
    free(nums);
    free(queries);
    free(answer);
    free(order);
    free(marked);
    return 0;
}
