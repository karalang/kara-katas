// LeetCode #1995: Count Special Quadruplets -- bench, the ★ arm in C
#include <stdio.h>
#include <stdlib.h>

static long long count_quadruplets(const long long *nums, int n) {
    long long *gaps = calloc(101, sizeof(long long));
    long long total = 0;
    for (int b = n - 3; b >= 1; b--) {
        int c = b + 1;
        for (int d = c + 1; d < n; d++) {
            long long gap = nums[d] - nums[c];
            if (gap > 0) gaps[gap]++;
        }
        for (int a = 0; a < b; a++) {
            long long sum = nums[a] + nums[b];
            if (sum <= 100) total += gaps[sum];
        }
    }
    free(gaps);
    return total;
}

static long long seed = 1995;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static long long lists[10][50];

int main(void) {
    for (int t = 0; t < 10; t++)
        for (int i = 0; i < 50; i++) lists[t][i] = 1 + next_random() % 30;
    long long check = 0;
    for (int r = 0; r < 30000; r++) {
        check = (check * 31 + count_quadruplets(lists[check % 10], 50)) % 1000000007;
    }
    printf("30000 calls: checksum %lld\n", check);
    return 0;
}
