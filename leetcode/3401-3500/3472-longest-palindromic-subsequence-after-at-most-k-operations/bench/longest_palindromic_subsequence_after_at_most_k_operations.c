// LeetCode #3472 bench -- C: the star arm (minimum
// operations for every length in every interval,
// three rolling flat layers) on 16 random strings of
// n = 200 (the constraint maximum) from the LCG,
// letters in a..z, at k = 100 -- below the
// 13 * 100 = 1300 saturation point, so no call takes
// the whole-string shortcut and every call sweeps
// the full interval-by-length table. The checksum
// folds in each answer.
#include <stdio.h>
#include <string.h>

#define N 200
#define WIDTH 201
#define INF 1000000000LL

static long long longest_palindromic_subsequence(const char *s,
                                                 long long k) {
    static long long layers[3][N * WIDTH];
    long long codes[N];
    for (int i = 0; i < N; i++) codes[i] = s[i] - 'a';
    if (k >= 13 * (N / 2)) return N;
    long long *prev2 = layers[0];
    long long *prev1 = layers[1];
    long long *cur = layers[2];
    for (int i = 0; i < N * WIDTH; i++) prev2[i] = prev1[i] = INF;
    for (int i = 0; i < N; i++) {
        prev2[i * WIDTH] = 0;
        prev1[i * WIDTH] = 0;
        prev1[i * WIDTH + 1] = 0;
    }
    for (int length = 2; length <= N; length++) {
        for (int i = 0; i < N * WIDTH; i++) cur[i] = INF;
        for (int i = 0; i + length <= N; i++) {
            int j = i + length - 1;
            long long d = codes[i] - codes[j];
            if (d < 0) d = -d;
            long long pair = d < 26 - d ? d : 26 - d;
            int row = i * WIDTH;
            cur[row] = 0;
            cur[row + 1] = 0;
            for (int l = 2; l <= length; l++) {
                long long best = prev1[row + l];
                if (prev1[row + WIDTH + l] < best)
                    best = prev1[row + WIDTH + l];
                long long paired = prev2[row + WIDTH + l - 2] + pair;
                if (paired < best) best = paired;
                cur[row + l] = best;
            }
        }
        long long *tmp = prev2;
        prev2 = prev1;
        prev1 = cur;
        cur = tmp;
    }
    long long ans = 0;
    for (int l = 0; l <= N; l++)
        if (prev1[l] <= k) ans = l;
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    char s[N + 1];
    long long seed = 3472;
    long long check = 0;
    for (int c = 0; c < 16; c++) {
        for (int i = 0; i < N; i++)
            s[i] = (char)('a' + next_random(&seed) % 26);
        s[N] = '\0';
        check = (check * 131
                 + longest_palindromic_subsequence(s, 100))
                % 1000000007;
    }
    printf("16 random cases: checksum %lld\n", check);
    return 0;
}
