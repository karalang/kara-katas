/* Bench for LeetCode #3734: the star
 * arm on 2000 cases generated in the
 * loop, each an s built as a drawn half
 * of 150 letters over 'a'..'z' plus its
 * reverse (length 300, always
 * palindromic-permutable, so the arm
 * does its full match/pivot work rather
 * than exiting on odd counts) and then a
 * target of 300 letters over 'a'..'z',
 * from the LCG seeded 3734 (state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. Generation
 * is inside the timed region for every
 * implementation. The sink folds each
 * answer string with fold_str
 * (fold(check, len), then fold(acc, code)
 * per character, fold(c, v) = (c * 131 +
 * v) % 1000000007) and prints "2000
 * cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define N 300
#define M 150

static int build_palindrome(const char *half,
                            int hlen,
                            int mid_code,
                            char *out) {
    int len = 0;
    for (int i = 0; i < hlen; i++)
        out[len++] = half[i];
    if (mid_code >= 0)
        out[len++] = (char)('a' + mid_code);
    for (int i = hlen - 1; i >= 0; i--)
        out[len++] = half[i];
    return len;
}

static int greater_than(const char *a,
                        const char *b, int n) {
    for (int i = 0; i < n; i++) {
        if (a[i] != b[i]) return a[i] > b[i];
    }
    return 0;
}

static int smallest_palindromic_permutation_greater(
        const char *s, const char *target,
        char *out) {
    long long counts[26] = {0};
    for (int i = 0; i < N; i++)
        counts[s[i] - 'a']++;
    int odd = 0;
    int mid_code = -1;
    for (int c = 0; c < 26; c++) {
        if (counts[c] % 2 == 1) {
            odd++;
            mid_code = c;
        }
    }
    if (odd > 1) return 0;
    long long half[26];
    for (int c = 0; c < 26; c++)
        half[c] = counts[c] / 2;
    long long pref_counts[26] = {0};
    for (int i = 0; i < M; i++)
        pref_counts[target[i] - 'a']++;
    int match_ok = 1;
    for (int c = 0; c < 26; c++)
        if (pref_counts[c] != half[c])
            match_ok = 0;
    if (match_ok) {
        int len = build_palindrome(
            target, M, mid_code, out);
        if (greater_than(out, target, N))
            return len;
    }
    long long rest[26];
    for (int c = 0; c < 26; c++)
        rest[c] = half[c];
    int best_pos = -1;
    int best_char = 0;
    for (int i = 0; i < M; i++) {
        int t = target[i] - 'a';
        int c = t + 1;
        while (c < 26 && rest[c] == 0) c++;
        if (c < 26) {
            best_pos = i;
            best_char = c;
        }
        if (rest[t] == 0) break;
        rest[t]--;
    }
    if (best_pos < 0) return 0;
    long long suffix[26];
    for (int c = 0; c < 26; c++)
        suffix[c] = half[c];
    for (int i = 0; i < best_pos; i++)
        suffix[target[i] - 'a']--;
    suffix[best_char]--;
    char h[M];
    int hlen = 0;
    for (int i = 0; i < best_pos; i++)
        h[hlen++] = target[i];
    h[hlen++] = (char)('a' + best_char);
    for (int c = 0; c < 26; c++)
        for (long long t = 0; t < suffix[c];
             t++)
            h[hlen++] = (char)('a' + c);
    return build_palindrome(h, hlen,
                            mid_code, out);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

static void gen_string(char *s, int len,
                       long long *seed) {
    for (int i = 0; i < len; i++)
        s[i] = (char)('a'
            + next_random(seed) % 26);
}

int main(void) {
    long long seed = 3734;
    long long check = 0;
    char half[M], s[N], target[N], ans[N];
    for (int c = 0; c < 2000; c++) {
        gen_string(half, M, &seed);
        for (int i = 0; i < M; i++) {
            s[i] = half[i];
            s[M + i] = half[M - 1 - i];
        }
        gen_string(target, N, &seed);
        int len = smallest_palindromic_permutation_greater(
            s, target, ans);
        check = (check * 131 + len)
            % 1000000007LL;
        for (int i = 0; i < len; i++)
            check = (check * 131 + ans[i])
                % 1000000007LL;
    }
    printf("2000 cases: checksum %lld\n",
           check);
    return 0;
}
