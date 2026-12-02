// LeetCode #3113 bench -- the ★ arm: a strictly falling stack of
// (value, copies); each value pops the smaller ones, joins an equal top
// or starts its own entry, and ends as many subarrays as the top's
// copies.
#include <stdio.h>
#include <stdlib.h>

static long long number_of_subarrays(const long long *nums, long n, long long *values, long long *copies) {
    long top = 0;
    long long count = 0;
    for (long i = 0; i < n; i++) {
        long long x = nums[i];
        while (top > 0 && values[top - 1] < x) top--;
        if (top > 0 && values[top - 1] == x) {
            copies[top - 1]++;
        } else {
            values[top] = x;
            copies[top] = 1;
            top++;
        }
        count += copies[top - 1];
    }
    return count;
}

static long long seed = 3113;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 20;
    const long n = 500000;
    // values from 1 to 1000, so equal values meet often
    long long *cases = malloc(sizeof(long long) * count * n);
    for (long j = 0; j < (long)count * n; j++) cases[j] = 1 + next_random() % 1000;
    long long *values = malloc(sizeof(long long) * n);
    long long *copies = malloc(sizeof(long long) * n);
    long long check = 0;
    for (int c = 0; c < count; c++) check = (check * 31 + number_of_subarrays(cases + (long)c * n, n, values, copies)) % 1000000007;
    printf("%d arrays of %ld values: checksum %lld\n", count, n, check);
    free(copies);
    free(values);
    free(cases);
    return 0;
}
