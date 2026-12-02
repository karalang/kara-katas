/* LeetCode #2572: Count the Number of Square-Free Subsets -- the ★ arm's
 * subsets counted by prime mask, benched; mirrors square.kara. */
#include <stdint.h>
#include <stdio.h>

#define MOD 1000000007LL
#define COUNT 100
#define N 1000

static const int64_t PRIMES[10] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29};

static int64_t seed = 2572;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

/* the mask of x's primes, or -1 when a square divides it */
static int64_t prime_mask(int64_t x) {
    int64_t mask = 0;
    for (int i = 0; i < 10; i++) {
        int64_t p = PRIMES[i];
        if (x % (p * p) == 0) return -1;
        if (x % p == 0) mask |= (int64_t)1 << i;
    }
    return mask;
}

static int64_t square_free_subsets(const int64_t *nums, int n) {
    static int64_t ways[1 << 10];
    for (int i = 0; i < 1 << 10; i++) ways[i] = 0;
    ways[0] = 1;
    for (int j = 0; j < n; j++) {
        int64_t m = prime_mask(nums[j]);
        if (m >= 0) {
            for (int64_t mask = (1 << 10) - 1; mask >= 0; mask--) {
                if ((mask & m) == 0) ways[mask | m] = (ways[mask | m] + ways[mask]) % MOD;
            }
        }
    }
    int64_t sum = 0;
    for (int i = 0; i < 1 << 10; i++) sum += ways[i];
    return (sum - 1) % MOD;
}

int main(void) {
    static int64_t arrays[COUNT][N];
    for (int a = 0; a < COUNT; a++)
        for (int i = 0; i < N; i++) arrays[a][i] = next_random() % 30 + 1;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int a = 0; a < COUNT; a++) {
            int64_t at = next_random() % N;
            arrays[a][at] = next_random() % 30 + 1;
        }
        int64_t start = check % COUNT;
        for (int64_t i = 0; i < COUNT; i++)
            check = (check * 31 + square_free_subsets(arrays[(start + i) % COUNT], N) + pass) % MOD;
    }
    printf("10 passes over 100 arrays of 1000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
