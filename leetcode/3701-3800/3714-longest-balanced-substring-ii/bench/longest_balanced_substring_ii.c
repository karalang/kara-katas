/* Bench for LeetCode #3714: the star arm
 * on 20 cases generated in the loop, each a
 * 20000-character string over 'a'..'c' from
 * the LCG seeded 3714 (state = (state *
 * 1103515245 + 12345) % 2147483648, draw =
 * state / 65536), continuing across cases.
 * Each case splits by distinct count:
 * longest run, per-pair prefix-difference
 * maps with the third character as barrier,
 * and a map from the pair of prefix
 * differences to its first position;
 * generation is inside the timed region for
 * every implementation. The sink folds each
 * answer with fold(check, ans) =
 * (check * 131 + ans) % 1000000007 and
 * prints "20 cases: checksum N". The maps
 * are a small open-addressing hash table
 * with epoch-stamped slots (barrier resets
 * bump the epoch instead of clearing)
 * keyed by one or two long longs. */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 20000
#define TSIZE 65536

typedef struct {
    long long k1, k2, v;
    int epoch;
} Entry;

static unsigned long long mix(long long k1, long long k2) {
    unsigned long long h =
        (unsigned long long)(k1 + 1000003LL) * 1000003ULL
        ^ (unsigned long long)(k2 - 999983LL) * 999979ULL;
    h ^= h >> 33;
    h *= 0xff51afd7ed558ccdULL;
    h ^= h >> 33;
    return h;
}

/* Returns 1 and sets *out if present; else
 * inserts (k1, k2) -> v and returns 0. */
static int get_or_insert(Entry *t, int epoch, long long k1,
                         long long k2, long long v,
                         long long *out) {
    unsigned long long h = mix(k1, k2) & (TSIZE - 1);
    while (t[h].epoch == epoch) {
        if (t[h].k1 == k1 && t[h].k2 == k2) {
            *out = t[h].v;
            return 1;
        }
        h = (h + 1) & (TSIZE - 1);
    }
    t[h].epoch = epoch;
    t[h].k1 = k1;
    t[h].k2 = k2;
    t[h].v = v;
    return 0;
}

static long long pair_best(char *s, char x, char y) {
    Entry *t = calloc(TSIZE, sizeof(Entry));
    long long dummy;
    int epoch = 1;
    get_or_insert(t, epoch, 0, 0, -1, &dummy);
    long long diff = 0;
    long long best = 0;
    for (int i = 0; i < N; i++) {
        if (s[i] != x && s[i] != y) {
            epoch += 1;
            get_or_insert(t, epoch, 0, 0, i, &dummy);
            diff = 0;
        } else {
            diff += (s[i] == x) ? 1 : -1;
            long long j;
            if (get_or_insert(t, epoch, diff, 0, i, &j)) {
                if (i - j > best) best = i - j;
            }
        }
    }
    free(t);
    return best;
}

static long long longest_balanced(char *s) {
    long long best = 0;
    long long run = 0;
    for (int i = 0; i < N; i++) {
        if (i > 0 && s[i] == s[i - 1])
            run += 1;
        else
            run = 1;
        if (run > best) best = run;
    }
    const char pairs[3][2] = {
        {'a', 'b'}, {'a', 'c'}, {'b', 'c'}};
    for (int p = 0; p < 3; p++) {
        long long got =
            pair_best(s, pairs[p][0], pairs[p][1]);
        if (got > best) best = got;
    }
    Entry *t = calloc(TSIZE, sizeof(Entry));
    long long dummy;
    get_or_insert(t, 1, 0, 0, -1, &dummy);
    long long ca = 0, cb = 0, cc = 0;
    for (int i = 0; i < N; i++) {
        if (s[i] == 'a') ca += 1;
        else if (s[i] == 'b') cb += 1;
        else cc += 1;
        long long j;
        if (get_or_insert(t, 1, ca - cb, ca - cc, i, &j)) {
            if (i - j > best) best = i - j;
        }
    }
    free(t);
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const char *letters = "abc";
    long long seed = 3714;
    long long check = 0;
    char s[N + 1];
    s[N] = '\0';
    for (int c = 0; c < 20; c++) {
        for (int t = 0; t < N; t++)
            s[t] = letters[next_random(&seed) % 3];
        check = (check * 131
            + longest_balanced(s))
            % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
