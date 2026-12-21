// LeetCode #1437 bench -- C: the star arm (last-one scan), same workload.
#include <stdio.h>
#include <stdlib.h>
static int k_length_apart(const int *nums, long n, int k) {
    long last = -1;
    for (long i = 0; i < n; i++) {
        if (nums[i] == 1) {
            if (last >= 0 && i - last - 1 < k) return 0;
            last = i;
        }
    }
    return 1;
}
int main(void) {
    long seed = 1437;
    long check = 0;
    int *nums = malloc(100000 * sizeof(int));
    for (int round = 0; round < 200; round++) {
        for (long i = 0; i < 100000; i++) {
            seed = (seed * 1103515245L + 12345) % 2147483648L;
            nums[i] = i % 100 == 0 ? 1 : 0;
        }
        check = (check * 131 + k_length_apart(nums, 100000, 99)) % 1000000007L;
    }
    printf("200 rounds of 100000 numbers: checksum %ld\n", check);
    free(nums);
    return 0;
}
