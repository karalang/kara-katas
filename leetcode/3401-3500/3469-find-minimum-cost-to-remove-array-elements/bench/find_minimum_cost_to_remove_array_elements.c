// LeetCode #3469 bench -- C: the star arm (bottom-up
// DP over the (first, i) state with two rolling rows)
// on 40 random arrays of n = 1000 from the LCG, values
// in 1..1000000 -- n at the constraint maximum, so
// each case runs about n^2/4 DP states. The checksum
// folds in each answer.
#include <stdio.h>

#define N 1000

static long long llmax(long long a, long long b) { return a > b ? a : b; }
static long long llmin(long long a, long long b) { return a < b ? a : b; }

static long long min_cost(const long long *nums) {
    static long long dp_next[N];
    static long long dp_cur[N];
    long long top;
    if (N % 2 == 1) {
        for (int first = 0; first < N; first++)
            dp_next[first] = nums[first];
        top = N - 2;
    } else {
        for (int first = 0; first < N - 1; first++)
            dp_next[first] = llmax(nums[first], nums[N - 1]);
        top = N - 3;
    }
    for (long long i = top; i >= 1; i -= 2) {
        for (long long first = 0; first < i; first++) {
            long long a = nums[first];
            long long b = nums[i];
            long long c = nums[i + 1];
            long long cand1 = llmax(a, b) + dp_next[i + 1];
            long long cand2 = llmax(a, c) + dp_next[i];
            long long cand3 = llmax(b, c) + dp_next[first];
            dp_cur[first] = llmin(cand1, llmin(cand2, cand3));
        }
        for (int first = 0; first < N; first++)
            dp_next[first] = dp_cur[first];
    }
    return dp_next[0];
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long nums[N];
    long long seed = 3469;
    long long check = 0;
    for (int c = 0; c < 40; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = 1 + next_random(&seed) % 1000000;
        check = (check * 131 + min_cost(nums)) % 1000000007;
    }
    printf("40 random cases: checksum %lld\n", check);
    return 0;
}
