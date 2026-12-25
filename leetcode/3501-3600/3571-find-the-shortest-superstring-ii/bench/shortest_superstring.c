/* LeetCode #3571 bench -- C: the star
 * arm (KMP automaton overlap in both
 * directions, containment first) on
 * 20000 pairs of length-100 strings
 * over a 4-letter alphabet, generated
 * in the loop from the LCG (seed 3571,
 * continuing across pairs): s1's 100
 * letters, then s2's, each 'a' plus a
 * draw modulo 4. Generation is inside
 * the timed region for every
 * implementation. The checksum folds
 * in every result as its length, then
 * each letter's character code, every
 * step folding as check = (check * 131
 * + got) % 1000000007. */

#include <stdio.h>
#include <string.h>

static int kmp_overlap(const char *text, int n,
                       const char *pat, int m) {
    int pi[100];
    int k = 0;
    pi[0] = 0;
    for (int i = 1; i < m; i++) {
        while (k > 0 && pat[i] != pat[k])
            k = pi[k - 1];
        if (pat[i] == pat[k])
            k++;
        pi[i] = k;
    }
    int state = 0;
    for (int i = 0; i < n; i++) {
        while (state > 0 && text[i] != pat[state])
            state = pi[state - 1];
        if (text[i] == pat[state])
            state++;
        if (state == m)
            state = pi[state - 1];
    }
    return state;
}

/* Writes the canonical shortest
 * superstring into out (201 bytes) and
 * returns its length. */
static int shortest_superstring(const char *s1,
                                const char *s2,
                                char *out) {
    int n = (int)strlen(s1);
    int m = (int)strlen(s2);
    if (strstr(s1, s2) || strstr(s2, s1)) {
        const char *longer = n >= m ? s1 : s2;
        int len = n >= m ? n : m;
        memcpy(out, longer, len + 1);
        return len;
    }
    int o12 = kmp_overlap(s1, n, s2, m);
    int o21 = kmp_overlap(s2, m, s1, n);
    if (o12 >= o21) {
        memcpy(out, s1, n);
        memcpy(out + n, s2 + o12, m - o12 + 1);
        return n + m - o12;
    }
    memcpy(out, s2, m);
    memcpy(out + m, s1 + o21, n - o21 + 1);
    return n + m - o21;
}

static long long fold_check(long long check,
                            long long got) {
    return (check * 131 + got) % 1000000007LL;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3571;
    long long check = 0;
    char s1[101], s2[101], out[201];
    for (int c = 0; c < 20000; c++) {
        for (int i = 0; i < 100; i++)
            s1[i] = (char)(97 + next_random(&seed) % 4);
        s1[100] = '\0';
        for (int i = 0; i < 100; i++)
            s2[i] = (char)(97 + next_random(&seed) % 4);
        s2[100] = '\0';
        int len = shortest_superstring(s1, s2, out);
        check = fold_check(check, len);
        for (int i = 0; i < len; i++)
            check = fold_check(check, out[i]);
    }
    printf("20000 cases: checksum %lld\n", check);
    return 0;
}
