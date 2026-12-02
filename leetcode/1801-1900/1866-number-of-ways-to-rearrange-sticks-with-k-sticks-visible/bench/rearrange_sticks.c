// LeetCode #1866: Number of Ways to Rearrange Sticks With K Sticks Visible
// -- the bench in C: the same ★ algorithm and workload as
// rearrange_sticks.kara.
#include <stdint.h>
#include <stdio.h>

#define MOD 1000000007LL

static int64_t ways[1001];

static int64_t rearrange_sticks(int64_t n, int64_t k) {
    for (int64_t j = 0; j <= k; j++) ways[j] = 0;
    ways[0] = 1;
    for (int64_t i = 1; i <= n; i++) {
        for (int64_t j = k; j >= 1; j--) ways[j] = (ways[j - 1] + (i - 1) * ways[j]) % MOD;
        ways[0] = 0;
    }
    return ways[k];
}

int main(void) {
    int64_t check = 0;
    for (int64_t call = 0; call < 600; call++) {
        int64_t r = check * 7 + call;
        int64_t n = 500 + r % 501;
        int64_t k = 1 + r % n;
        check = (check * 31 + rearrange_sticks(n, k)) % 1000000007;
    }
    printf("600 calls: checksum %lld\n", (long long)check);
    return 0;
}
