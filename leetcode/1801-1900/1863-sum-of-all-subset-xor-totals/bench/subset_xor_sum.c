// LeetCode #1863: Sum of All Subset XOR Totals -- the bench in C: the same
// ★ algorithm and workload as subset_xor_sum.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 1863;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t subset_xor_sum(const int64_t *nums, int64_t n) {
    int64_t any = 0;
    for (int64_t i = 0; i < n; i++) any |= nums[i];
    return any << (n - 1);
}

int main(void) {
    static int64_t lists[1000][12];
    static int64_t lens[1000];
    for (int i = 0; i < 1000; i++) {
        lens[i] = 1 + next_random() % 12;
        for (int64_t j = 0; j < lens[i]; j++) lists[i][j] = 1 + next_random() % 20;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 20000000; call++) {
        int64_t k = (check * 7 + call) % 1000;
        check = (check * 31 + subset_xor_sum(lists[k], lens[k])) % 1000000007;
    }
    printf("20000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
