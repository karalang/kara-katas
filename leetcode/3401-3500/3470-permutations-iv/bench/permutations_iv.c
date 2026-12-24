// LeetCode #3470 bench -- C: the star arm
// (lexicographic construction with a capped factorial
// table) on 2000 queries from the LCG, n in 90..100
// and k in 1..10^15, at the top of the constraint
// range so the capped counts are the work. Generation
// is inside the timed region; the checksum folds in
// each result's length and then each element.
#include <stdio.h>

#define CAP 1000000000000001LL

/* Writes the answer into out and returns its length
   (0 for the empty answer). */
static int permute(long long n, long long k, long long *out) {
    if (n < 1 || k < 1) return 0;
    long long fact[51];
    fact[0] = 1;
    for (long long i = 1; i < 51; i++) {
        long long prev = fact[i - 1];
        fact[i] = prev > CAP / i ? CAP : prev * i;
    }
    int used[101] = {0};
    long long odds = (n + 1) / 2;
    long long evens = n / 2;
    long long rank = k;
    /* The parity the previous pick forbids; 2 forbids
       nothing, which is the first position. */
    long long prev_parity = 2;
    int len = 0;
    for (long long pos = 0; pos < n; pos++) {
        long long picked = 0;
        for (long long v = 1; v < n + 1; v++) {
            if (used[v] || v % 2 == prev_parity) continue;
            long long rest_odds = odds - v % 2;
            long long rest_evens = evens - (1 - v % 2);
            long long rest = rest_odds + rest_evens;
            long long block;
            if (rest == 0) {
                block = 1;
            } else {
                /* The next position needs the parity
                   opposite v, filling ceil(rest / 2) of
                   the remaining slots. */
                long long need = (rest + 1) / 2;
                int feasible = v % 2 == 1
                    ? (rest_evens == need && rest_odds == rest - need)
                    : (rest_odds == need && rest_evens == rest - need);
                if (!feasible)
                    block = 0;
                else if (fact[rest_odds] > CAP / fact[rest_evens])
                    block = CAP;
                else
                    block = fact[rest_odds] * fact[rest_evens];
            }
            if (rank > block) {
                rank -= block;
            } else {
                picked = v;
                break;
            }
        }
        if (picked == 0) return 0;
        used[picked] = 1;
        odds -= picked % 2;
        evens -= 1 - picked % 2;
        prev_parity = picked % 2;
        out[len++] = picked;
    }
    return len;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3470;
    long long check = 0;
    long long out[100];
    for (int query = 0; query < 2000; query++) {
        long long n = 90 + next_random(&seed) % 11;
        long long a = next_random(&seed);
        long long b = next_random(&seed);
        long long c = next_random(&seed);
        long long d = next_random(&seed);
        long long raw = ((a * 32768 + b) * 32768 + c) * 32768 + d;
        long long k = 1 + raw % 1000000000000000LL;
        int len = permute(n, k, out);
        check = (check * 131 + len) % 1000000007;
        for (int i = 0; i < len; i++)
            check = (check * 131 + out[i]) % 1000000007;
    }
    printf("2000 queries: checksum %lld\n", check);
    return 0;
}
