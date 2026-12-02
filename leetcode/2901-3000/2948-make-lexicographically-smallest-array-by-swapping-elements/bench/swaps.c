// LeetCode #2948: Make Lexicographically Smallest Array by Swapping
// Elements -- C mirror of swaps.kara (★): the numbers sorted with their
// places by qsort, cut into runs, each run's places sorted.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { int64_t value, place; } pair;

static int cmp_pair(const void *a, const void *b) {
    const pair *x = a, *y = b;
    if (x->value != y->value) return (x->value > y->value) - (x->value < y->value);
    return (x->place > y->place) - (x->place < y->place);
}

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static void smallest(const int64_t *nums, int64_t n, int64_t limit, int64_t *answer) {
    pair *order = malloc(sizeof(pair) * n);
    int64_t *places = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) { order[i].value = nums[i]; order[i].place = i; }
    qsort(order, n, sizeof(pair), cmp_pair);
    int64_t start = 0;
    while (start < n) {
        int64_t end = start + 1;
        while (end < n && order[end].value - order[end - 1].value <= limit) end++;
        for (int64_t t = start; t < end; t++) places[t - start] = order[t].place;
        qsort(places, end - start, sizeof(int64_t), cmp_i64);
        for (int64_t t = 0; t < end - start; t++) answer[places[t]] = order[start + t].value;
        start = end;
    }
    free(order); free(places);
}

static int64_t seed = 2948;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 20, rounds = 3, n = 100000;
    int64_t *nums = malloc(sizeof(int64_t) * n * count);
    int64_t *answer = malloc(sizeof(int64_t) * n);
    for (int64_t k = 0; k < n * count; k++) {
        int64_t a = next_random();
        nums[k] = 1 + (a * 32768 + next_random()) % 1000000000;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++) {
            smallest(nums + n * c, n, 20000, answer);
            for (int64_t i = 0; i < n; i++) check = (check * 31 + answer[i] + round) % 1000000007;
        }
    printf("%lld arrays of 100000 numbers, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    free(nums); free(answer);
    return 0;
}
