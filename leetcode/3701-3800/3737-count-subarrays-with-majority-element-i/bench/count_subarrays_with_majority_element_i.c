/* Bench for LeetCode #3737: the star
 * arm on 1000 cases generated in the
 * loop, each nums of length 1000 (the
 * constraint cap) with values drawn as
 * 2, 2, 1, 3 uniformly, so target 2 is
 * half the draws and the prefix sums
 * wander around 0, from the LCG seeded
 * 3737 (state = (state * 1103515245 +
 * 12345) % 2147483648, draw = state /
 * 65536), continuing across cases.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds each answer with fold(check,
 * ans), fold(c, v) = (c * 131 + v) %
 * 1000000007, and prints "1000 cases:
 * checksum N". */

#include <stdio.h>
#include <string.h>

#define N 1000

static void bit_add(long long *bit, int idx) {
    for (int i = idx; i < 2 * N + 4;
         i += i & -i)
        bit[i] += 1;
}

static long long bit_sum(
        const long long *bit, int idx) {
    long long total = 0;
    for (int i = idx; i > 0; i -= i & -i)
        total += bit[i];
    return total;
}

static long long
count_subarrays_with_majority_element_i(
        const long long *nums,
        long long target) {
    long long bit[2 * N + 4];
    memset(bit, 0, sizeof(bit));
    int offset = N + 1;
    int pref = 0;
    long long ans = 0;
    bit_add(bit, pref + offset);
    for (int i = 0; i < N; i++) {
        pref += nums[i] == target ? 1 : -1;
        ans += bit_sum(bit,
                       pref + offset - 1);
        bit_add(bit, pref + offset);
    }
    return ans;
}

static long long next_random(
        long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3737;
    long long check = 0;
    long long nums[N];
    for (int c = 0; c < 1000; c++) {
        for (int i = 0; i < N; i++) {
            long long k =
                next_random(&seed) % 4;
            nums[i] = k < 2 ? 2
                : (k == 2 ? 1 : 3);
        }
        long long ans =
            count_subarrays_with_majority_element_i(nums, 2);
        check = (check * 131 + ans)
            % 1000000007LL;
    }
    printf("1000 cases: checksum %lld\n",
           check);
    return 0;
}
