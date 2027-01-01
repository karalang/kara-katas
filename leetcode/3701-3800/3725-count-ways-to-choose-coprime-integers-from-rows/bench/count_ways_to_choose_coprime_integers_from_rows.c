/* Bench for LeetCode #3725: the star
 * arm on 100 cases generated in the
 * loop, each a 60x60 matrix with values
 * in 1..150, from the LCG seeded 3725
 * (state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536),
 * continuing across cases. Each case
 * runs the Mobius inclusion: dp[d] is
 * the product over rows of that row's
 * count of multiples of d, and the
 * answer is mu(d) * dp[d] summed over
 * d, modulo 1000000007. Generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * ((check * 131 + ans) % 1000000007 +
 * 1000000007) % 1000000007 and prints
 * "100 cases: checksum N". */

#include <stdio.h>

#define ROWS 60
#define COLS 60
#define MODV 1000000007LL

static long long mat[ROWS][COLS];
static long long dp[151];
static long long freq[151];

static long long mobius(long long d) {
    long long n = d;
    long long cnt = 0;
    for (long long p = 2; p * p <= n; p++) {
        if (n % p == 0) {
            cnt++;
            n /= p;
            if (n % p == 0)
                return 0;
        }
    }
    if (n > 1)
        cnt++;
    return cnt % 2 == 1 ? -1 : 1;
}

static long long count_coprime(void) {
    long long mx = 0;
    for (int i = 0; i < ROWS; i++)
        for (int j = 0; j < COLS; j++)
            if (mat[i][j] > mx)
                mx = mat[i][j];
    for (long long d = 0; d <= mx; d++)
        dp[d] = 1;
    for (int i = 0; i < ROWS; i++) {
        for (long long d = 0; d <= mx; d++)
            freq[d] = 0;
        for (int j = 0; j < COLS; j++)
            freq[mat[i][j]]++;
        for (long long d = 1; d <= mx; d++) {
            long long cnt = 0;
            for (long long mult = d;
                 mult <= mx; mult += d)
                cnt += freq[mult];
            dp[d] = dp[d] * cnt % MODV;
        }
    }
    long long ans = 0;
    for (long long d = 1; d <= mx; d++)
        ans += mobius(d) * dp[d];
    return ((ans % MODV) + MODV) % MODV;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3725;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < ROWS; i++)
            for (int j = 0; j < COLS; j++)
                mat[i][j] =
                    1 + next_random(&seed) % 150;
        check = ((check * 131 + count_coprime())
            % MODV + MODV) % MODV;
    }
    printf("100 cases: checksum %lld\n", check);
    return 0;
}
