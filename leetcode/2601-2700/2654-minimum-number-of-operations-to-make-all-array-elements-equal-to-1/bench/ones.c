// LeetCode #2654: Minimum Number of Operations to Make All Array Elements
// Equal to 1 -- the ★ arm in C, benched: with no 1 present, the gcd of the
// stretch from each place carried forward until it reaches 1, and the
// same workload as ones.kara.

#include <stdint.h>
#include <stdio.h>

#define N 3000

static int64_t seed = 2654;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t multiple(int64_t d) {
    int64_t a = next_random();
    int64_t b = next_random();
    return d * ((a * 32768 + b) % (1000000 / d) + 1);
}

static int64_t gcd(int64_t a, int64_t b) {
    while (b != 0) {
        int64_t r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static int64_t min_operations(const int64_t *nums, int64_t n) {
    int64_t ones = 0;
    for (int64_t i = 0; i < n; i++)
        if (nums[i] == 1) ones++;
    if (ones > 0) return n - ones;
    int64_t best = n + 1;
    for (int64_t i = 0; i < n; i++) {
        int64_t g = nums[i];
        for (int64_t j = i + 1; j < n; j++) {
            g = gcd(g, nums[j]);
            if (g == 1) {
                if (j - i + 1 < best) best = j - i + 1;
                break;
            }
        }
    }
    if (best > n) return -1;
    return best - 1 + n - 1;
}

int main(void) {
    static int64_t nums[N];
    static const int64_t divisors[3] = {6, 10, 15};
    for (int i = 0; i < N; i++) nums[i] = multiple(30);
    int64_t check = 0;
    for (int64_t pass = 0; pass < 40; pass++) {
        for (int k = 0; k < 2; k++) {
            int64_t a = next_random();
            int64_t b = next_random();
            int64_t i = (a * 32768 + b) % N;
            int64_t d = divisors[next_random() % 3];
            nums[i] = multiple(d);
        }
        for (int k = 0; k < 2; k++) {
            int64_t a = next_random();
            int64_t b = next_random();
            int64_t i = (a * 32768 + b) % N;
            nums[i] = multiple(30);
        }
        int64_t answer = min_operations(nums, N);
        check = (check * 1009 + answer + 1 + pass) % 1000000007;
    }
    printf("40 passes over 3000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
