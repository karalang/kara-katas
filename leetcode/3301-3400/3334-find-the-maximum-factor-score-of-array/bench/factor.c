// LeetCode #3334 -- the bench in C, the ★ arm: the gcd and the lcm of
// every prefix and of every suffix, so that taking out the number at `i`
// leaves the gcd of the prefix before it with the suffix after it, and
// the same for the lcm.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define ARRAYS 60000
#define N 100

static int64_t gcd(int64_t a, int64_t b) { return b == 0 ? a : gcd(b, a % b); }

static int64_t lcm(int64_t a, int64_t b) { return a / gcd(a, b) * b; }

static int64_t max_score(const int64_t *nums, int n) {
    int64_t *prefix_gcd = malloc((n + 1) * sizeof(int64_t));
    int64_t *prefix_lcm = malloc((n + 1) * sizeof(int64_t));
    int64_t *suffix_gcd = malloc((n + 1) * sizeof(int64_t));
    int64_t *suffix_lcm = malloc((n + 1) * sizeof(int64_t));
    prefix_gcd[0] = 0;
    prefix_lcm[0] = 1;
    for (int i = 0; i < n; i++) {
        prefix_gcd[i + 1] = gcd(prefix_gcd[i], nums[i]);
        prefix_lcm[i + 1] = lcm(prefix_lcm[i], nums[i]);
    }
    suffix_gcd[n] = 0;
    suffix_lcm[n] = 1;
    for (int i = n - 1; i >= 0; i--) {
        suffix_gcd[i] = gcd(suffix_gcd[i + 1], nums[i]);
        suffix_lcm[i] = lcm(suffix_lcm[i + 1], nums[i]);
    }
    int64_t best = prefix_gcd[n] * prefix_lcm[n];
    for (int i = 0; i < n; i++) {
        int64_t g = gcd(prefix_gcd[i], suffix_gcd[i + 1]);
        int64_t l = lcm(prefix_lcm[i], suffix_lcm[i + 1]);
        if (g * l > best) best = g * l;
    }
    free(prefix_gcd);
    free(prefix_lcm);
    free(suffix_gcd);
    free(suffix_lcm);
    return best;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 60000 arrays of 100 numbers, the constraints' most, all drawn
    // before any is answered: each a base of 1 to 6 times 1 to a top that
    // keeps it at most 30
    int64_t seed = 3334;
    int64_t *arrays = malloc((size_t)ARRAYS * N * sizeof(int64_t));
    for (int a = 0; a < ARRAYS; a++) {
        int64_t base = 1 + next_random(&seed) % 6;
        int64_t top = 1 + next_random(&seed) % (30 / base);
        for (int i = 0; i < N; i++) arrays[(size_t)a * N + i] = base * (1 + next_random(&seed) % top);
    }
    int64_t total = 0, check = 0;
    for (int a = 0; a < ARRAYS; a++) {
        int64_t score = max_score(arrays + (size_t)a * N, N);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    printf("%d arrays of 100 numbers: sum %lld, checksum %lld\n", ARRAYS, (long long)total, (long long)check);
    free(arrays);
    return 0;
}
