// LeetCode #3485 bench -- C: the star arm (count every
// prefix, keep the best and second-best counts and the
// argmax prefix per depth, answer each removal by
// checking depths from the top down) on 100 random
// instances of n = 1000 words of length 10 over the
// first 4 letters from the LCG (seed 3485), k = 10.
// Generation is inside the timed region. The prefix map
// is a flat open-addressing hash table where the other
// mirrors use a map of strings. The checksum folds in
// each answer element.
#include <stdio.h>
#include <string.h>

#define N 1000
#define LEN 10
#define K 10
#define TABLE 32768

static char words[N][LEN + 1];
static char table_key[TABLE][LEN + 1];
static long long table_count[TABLE];
static long long best[LEN + 1];
static long long second[LEN + 1];
static char argmax[LEN + 1][LEN + 1];

static unsigned long long hash_prefix(const char *p, int d) {
    unsigned long long h = 1469598103934665603ULL;
    for (int i = 0; i < d; i++) {
        h ^= (unsigned char)p[i];
        h *= 1099511628211ULL;
    }
    return h;
}

// bump the count of the length-d prefix of w, return it
static long long bump(const char *w, int d) {
    unsigned long long slot = hash_prefix(w, d) & (TABLE - 1);
    while (table_count[slot] > 0 &&
           ((int)strlen(table_key[slot]) != d ||
            memcmp(table_key[slot], w, d) != 0)) {
        slot = (slot + 1) & (TABLE - 1);
    }
    if (table_count[slot] == 0) {
        memcpy(table_key[slot], w, d);
        table_key[slot][d] = '\0';
    }
    return ++table_count[slot];
}

static void solve(long long *check) {
    memset(table_count, 0, sizeof table_count);
    for (int d = 0; d <= LEN; d++) {
        best[d] = 0;
        second[d] = 0;
        argmax[d][0] = '\0';
    }
    for (int i = 0; i < N; i++) {
        for (int d = 1; d <= LEN; d++) {
            long long c = bump(words[i], d);
            if ((int)strlen(argmax[d]) == d &&
                memcmp(argmax[d], words[i], d) == 0) {
                best[d] = c;
            } else if (c > best[d]) {
                second[d] = best[d];
                best[d] = c;
                memcpy(argmax[d], words[i], d);
                argmax[d][d] = '\0';
            } else if (c > second[d]) {
                second[d] = c;
            }
        }
    }
    int top = 0;
    for (int d = 1; d <= LEN; d++)
        if (best[d] >= K) top = d;
    for (int i = 0; i < N; i++) {
        long long here = 0;
        for (int d = top; d >= 1; d--) {
            long long eff = best[d];
            if (memcmp(words[i], argmax[d], d) == 0) {
                long long dropped = best[d] - 1;
                eff = second[d] > dropped ? second[d] : dropped;
            }
            if (eff >= K) {
                here = d;
                break;
            }
        }
        *check = (*check * 131 + here) % 1000000007;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3485;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < LEN; j++)
                words[i][j] = (char)('a' + next_random(&seed) % 4);
            words[i][LEN] = '\0';
        }
        solve(&check);
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}
