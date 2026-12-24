// LeetCode #3445 bench -- C: the star arm
// (20 ordered digit pairs, one sliding-left-edge
// scan per pair with a four-entry parity table of
// minimum prefix differences) on 12 random cases
// from the LCG: length 18000..22000 over digits
// '0'..'4', k in 100..5099. The checksum folds in
// each case's answer. Generation is inside the
// timed region.
#include <stdio.h>
#include <stdlib.h>

#define INF 1000000000LL

static long long max_difference(const long long *digits, long long n,
                                long long k) {
    long long best = -INF;
    for (long long a = 0; a < 5; a++) {
        for (long long b = 0; b < 5; b++) {
            if (a == b) continue;
            long long cur_a = 0, cur_b = 0, pre_a = 0, pre_b = 0;
            long long left = -1;
            long long table[4] = {INF, INF, INF, INF};
            for (long long r = 0; r < n; r++) {
                long long d = digits[r];
                if (d == a) cur_a++;
                if (d == b) cur_b++;
                while (r - left >= k && cur_b - pre_b >= 2) {
                    long long idx = (pre_a % 2) * 2 + pre_b % 2;
                    if (pre_a - pre_b < table[idx]) {
                        table[idx] = pre_a - pre_b;
                    }
                    left++;
                    long long ld = digits[left];
                    if (ld == a) pre_a++;
                    if (ld == b) pre_b++;
                }
                long long want = ((cur_a % 2) ^ 1) * 2 + cur_b % 2;
                if (table[want] < INF) {
                    long long cand = cur_a - cur_b - table[want];
                    if (cand > best) best = cand;
                }
            }
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3445;
    long long check = 0;
    long long *digits = malloc(22000 * sizeof(long long));
    for (int c = 0; c < 12; c++) {
        long long n = 18000 + next_random(&seed) % 4001;
        long long k = 100 + next_random(&seed) % 5000;
        for (long long i = 0; i < n; i++) {
            digits[i] = next_random(&seed) % 5;
        }
        long long got = max_difference(digits, n, k);
        check = ((check * 131 + got) % 1000000007LL + 1000000007LL) %
                1000000007LL;
    }
    free(digits);
    printf("12 queries: checksum %lld\n", check);
    return 0;
}
