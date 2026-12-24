// LeetCode #3466 bench -- C: the star arm (the
// three-state Kadane DP) on 200 random cases of
// n = 100000 from the LCG, values in -1000..1000,
// lane1 drawn before lane2 in each case. The checksum
// folds in each answer, negative-safe.
#include <stdio.h>

#define N 100000

static long long max_ll(long long a, long long b) {
    return a > b ? a : b;
}

static long long max_coins(long long *lane1, long long *lane2) {
    long long s0 = -4000000000000000000LL;
    long long s1 = -4000000000000000000LL;
    long long s2 = -4000000000000000000LL;
    long long answer = -4000000000000000000LL;
    for (int i = 0; i < N; i++) {
        long long next0 = lane1[i] + max_ll(s0, 0);
        long long next1 = lane2[i] + max_ll(max_ll(s0, s1), 0);
        long long next2 = lane1[i] + max_ll(s1, s2);
        s0 = next0;
        s1 = next1;
        s2 = next2;
        answer = max_ll(max_ll(answer, s0), max_ll(s1, s2));
    }
    return answer;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long lane1[N];
    static long long lane2[N];
    long long seed = 3466;
    long long check = 0;
    for (int c = 0; c < 200; c++) {
        for (int i = 0; i < N; i++)
            lane1[i] = next_random(&seed) % 2001 - 1000;
        for (int i = 0; i < N; i++)
            lane2[i] = next_random(&seed) % 2001 - 1000;
        check = ((check * 131 + max_coins(lane1, lane2))
                 % 1000000007 + 1000000007) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
