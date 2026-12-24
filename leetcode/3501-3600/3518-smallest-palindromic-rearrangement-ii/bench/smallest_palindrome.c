// LeetCode #3518 bench -- C: the star arm
// (left-to-right rank walk over the half
// multiset, distinct-permutation counts
// capped at k + 1) on one length-10000
// palindrome -- 5000 half letters in a..z
// from the LCG (seed 3518), mirrored --
// queried 300 times with k in 1..=1000000
// drawn from the same LCG stream.
// Generation is inside the timed region;
// the 300 queries dominate it. The
// checksum folds in the last 64 bytes of
// each answer's first half, where the
// rank actually changes the answer (the
// prefix is the sorted half until the
// remaining permutations drop below k).
#include <stdio.h>
#include <string.h>

#define HALF_LEN 5000
#define N 10000

static char s[N + 1];
static char ans[N + 1];
static int half_letters[HALF_LEN];

static long long count_permutations(
        long long half[26], long long rem,
        long long cap) {
    long long ways = 1;
    long long left = rem;
    for (int c = 0; c < 26; c++) {
        long long cnt = half[c];
        if (cnt > 0) {
            long long take = cnt;
            if (left - cnt < take)
                take = left - cnt;
            long long comb = 1;
            for (long long step = 1;
                    step <= take; step++) {
                comb = comb * (left - step + 1)
                    / step;
                if (comb >= cap)
                    return cap;
            }
            ways = ways * comb;
            if (ways >= cap)
                return cap;
            left -= cnt;
        }
    }
    return ways;
}

/* Writes the answer into ans, returns its
 * length (0 for the empty answer). */
static int smallest_palindrome(long long k) {
    if (k < 1)
        return 0;
    long long freq[26] = {0};
    for (int i = 0; i < N; i++)
        freq[s[i] - 'a']++;
    long long half[26];
    long long half_len = 0;
    long long mid = -1;
    long long odd = 0;
    for (int c = 0; c < 26; c++) {
        half[c] = freq[c] / 2;
        half_len += half[c];
        if (freq[c] % 2 == 1) {
            odd++;
            mid = c;
        }
    }
    if (odd > 1)
        return 0;
    long long cap = k + 1;
    if (count_permutations(half, half_len, cap) < k)
        return 0;
    long long rank = k;
    long long rem = half_len;
    static long long chosen[HALF_LEN];
    long long n_chosen = 0;
    for (long long pos = 0; pos < half_len; pos++) {
        for (int c = 0; c < 26; c++) {
            if (half[c] > 0) {
                half[c]--;
                long long ways =
                    count_permutations(
                        half, rem - 1, cap);
                if (ways >= rank) {
                    chosen[n_chosen++] = c;
                    break;
                }
                rank -= ways;
                half[c]++;
            }
        }
        rem--;
    }
    int out = 0;
    for (long long i = 0; i < n_chosen; i++)
        ans[out++] = (char)('a' + chosen[i]);
    if (mid >= 0)
        ans[out++] = (char)('a' + mid);
    for (long long i = n_chosen - 1; i >= 0; i--)
        ans[out++] = (char)('a' + chosen[i]);
    ans[out] = '\0';
    return out;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3518;
    for (int i = 0; i < HALF_LEN; i++)
        half_letters[i] =
            (int)(next_random(&seed) % 26);
    for (int i = 0; i < HALF_LEN; i++) {
        s[i] = (char)('a' + half_letters[i]);
        s[N - 1 - i] = s[i];
    }
    s[N] = '\0';
    long long check = 0;
    for (int q = 0; q < 300; q++) {
        long long k = 1 + next_random(&seed) % 1000000;
        int len = smallest_palindrome(k);
        if (len == 0) {
            check = (check * 131) % 1000000007;
        } else {
            for (int j = 4936; j < 5000; j++)
                check = (check * 131
                    + (unsigned char)ans[j])
                    % 1000000007;
        }
    }
    printf("300 queries: checksum %lld\n", check);
    return 0;
}
