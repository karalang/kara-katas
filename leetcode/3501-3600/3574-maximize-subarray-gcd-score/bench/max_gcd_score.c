/* Bench for LeetCode #3574: the star arm
 * on 20 cases of n = 1500 with k = 750,
 * generated in the loop from the LCG (seed
 * 3574, continuing across cases): each
 * value combines two draws as
 * 1 + (hi * 32768 + lo) % 1000000000.
 * Generation is inside the timed region
 * for every implementation. The sink folds
 * every answer as check = (check * 131 +
 * got % 1000000007) % 1000000007 and prints
 * "20 cases: checksum N". */

#include <stdio.h>
#include <stdlib.h>

typedef long long i64;

static i64 gcd2(i64 a, i64 b) {
    while (b != 0) {
        i64 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static i64 valuation(i64 x) {
    i64 v = 0;
    while (x % 2 == 0) {
        x /= 2;
        v += 1;
    }
    return v;
}

static i64 max_gcd_score(const i64 *nums, i64 n, i64 k) {
    i64 *vals = malloc(sizeof(i64) * (size_t)n);
    for (i64 i = 0; i < n; i++) {
        vals[i] = valuation(nums[i]);
    }
    i64 best = 0;
    for (i64 i = 0; i < n; i++) {
        i64 g = 0;
        i64 minv = 64;
        i64 cnt = 0;
        for (i64 j = i; j < n; j++) {
            g = gcd2(g, nums[j]);
            if (vals[j] < minv) {
                minv = vals[j];
                cnt = 1;
            } else if (vals[j] == minv) {
                cnt += 1;
            }
            i64 gg = cnt <= k ? g * 2 : g;
            i64 score = (j - i + 1) * gg;
            if (score > best) {
                best = score;
            }
        }
    }
    free(vals);
    return best;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3574;
    i64 check = 0;
    i64 *nums = malloc(sizeof(i64) * 1500);
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < 1500; i++) {
            i64 hi = next_random(&seed);
            i64 lo = next_random(&seed);
            nums[i] = 1 + (hi * 32768 + lo) % 1000000000LL;
        }
        i64 got = max_gcd_score(nums, 1500, 750);
        check = (check * 131 + got % 1000000007LL) % 1000000007LL;
    }
    free(nums);
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
