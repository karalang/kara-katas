/* Bench for LeetCode #3720: the star
 * arm on 2000 cases generated in the
 * loop, each an s and then a target of
 * 300 letters over 'a'..'z' from the LCG
 * seeded 3720 (state = (state *
 * 1103515245 + 12345) % 2147483648, draw
 * = state / 65536), continuing across
 * cases. Each case walks the equal
 * prefix keeping letter counts and the
 * last feasible pivot, then emits the
 * pivot answer; generation is inside the
 * timed region for every implementation.
 * The sink folds each answer string with
 * fold_str (fold(check, len), then
 * fold(acc, code) per character, fold(c,
 * v) = (c * 131 + v) % 1000000007) and
 * prints "2000 cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define N 300

static int smallest_permutation_greater(
        const char *s, const char *target,
        char *out) {
    long long counts[26] = {0};
    for (int i = 0; i < N; i++)
        counts[s[i] - 'a']++;
    int best_pos = -1;
    int best_char = 0;
    for (int i = 0; i < N; i++) {
        int t = target[i] - 'a';
        int c = t + 1;
        while (c < 26 && counts[c] == 0) c++;
        if (c < 26) {
            best_pos = i;
            best_char = c;
        }
        if (counts[t] == 0) break;
        counts[t]--;
    }
    if (best_pos < 0) return 0;
    long long rest[26] = {0};
    for (int i = 0; i < N; i++)
        rest[s[i] - 'a']++;
    for (int i = 0; i < best_pos; i++)
        rest[target[i] - 'a']--;
    rest[best_char]--;
    int len = 0;
    for (int i = 0; i < best_pos; i++)
        out[len++] = target[i];
    out[len++] = (char)('a' + best_char);
    for (int c = 0; c < 26; c++)
        for (long long t = 0; t < rest[c]; t++)
            out[len++] = (char)('a' + c);
    return len;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

static void gen_string(char *s,
                       long long *seed) {
    for (int i = 0; i < N; i++)
        s[i] = (char)('a'
            + next_random(seed) % 26);
}

int main(void) {
    long long seed = 3720;
    long long check = 0;
    char s[N], target[N], ans[N];
    for (int c = 0; c < 2000; c++) {
        gen_string(s, &seed);
        gen_string(target, &seed);
        int len =
            smallest_permutation_greater(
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
