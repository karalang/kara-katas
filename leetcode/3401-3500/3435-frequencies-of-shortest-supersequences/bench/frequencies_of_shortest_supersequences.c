// LeetCode #3435 bench -- C: the star arm (doubled
// sets enumerated by increasing size with Gosper's
// hack, Kahn acyclicity check on the singles) on
// 4000 cases from the LCG, each with 12..14 letters
// and 36 random length-2 words, held as letter
// pairs. The checksum folds in the vector count and
// every entry of every sorted vector. Generation
// is inside the timed region.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int out[65536][26];

static int cmp_vec(const void *a, const void *b) {
    const int *x = a;
    const int *y = b;
    for (int i = 0; i < 26; i++) {
        if (x[i] != y[i]) {
            return x[i] - y[i];
        }
    }
    return 0;
}

static int solve(const int *us, const int *vs, int n) {
    int present[26] = {0};
    for (int w = 0; w < n; w++) {
        present[us[w]] = 1;
        present[vs[w]] = 1;
    }
    int letters[26];
    int index_of[26];
    int d = 0;
    for (int c = 0; c < 26; c++) {
        index_of[c] = -1;
        if (present[c]) {
            index_of[c] = d;
            letters[d++] = c;
        }
    }
    int indeg[26] = {0};
    int forced = 0;
    for (int w = 0; w < n; w++) {
        int u = index_of[us[w]];
        int v = index_of[vs[w]];
        if (u == v) {
            forced |= 1 << u;
        } else {
            indeg[v] |= 1 << u;
        }
    }
    int opt[26];
    int m = 0;
    for (int i = 0; i < d; i++) {
        if (!(forced >> i & 1)) {
            opt[m++] = i;
        }
    }
    for (int k = 0; k <= m; k++) {
        int count = 0;
        int mask = (1 << k) - 1;
        while (mask < (1 << m)) {
            int doubled = forced;
            for (int j = 0; j < m; j++) {
                if (mask >> j & 1) {
                    doubled |= 1 << opt[j];
                }
            }
            int alive = 0;
            for (int i = 0; i < d; i++) {
                if (!(doubled >> i & 1)) {
                    alive |= 1 << i;
                }
            }
            int acyclic = 1;
            while (alive) {
                int progressed = 0;
                for (int i = 0; i < d; i++) {
                    if ((alive >> i & 1) && !(indeg[i] & alive)) {
                        alive -= 1 << i;
                        progressed = 1;
                    }
                }
                if (!progressed) {
                    acyclic = 0;
                    break;
                }
            }
            if (acyclic) {
                memset(out[count], 0, sizeof(out[count]));
                for (int i = 0; i < d; i++) {
                    out[count][letters[i]] = 1 + (doubled >> i & 1);
                }
                count++;
            }
            if (k == 0) {
                break;
            }
            int c = mask & -mask;
            int r = mask + c;
            mask = (((r ^ mask) >> 2) / c) | r;
        }
        if (count > 0) {
            qsort(out, count, sizeof(out[0]), cmp_vec);
            return count;
        }
    }
    return 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3435;
    long long check = 0;
    for (int q = 0; q < 4000; q++) {
        int d = 12 + (int)(next_random(&seed) % 3);
        int us[36];
        int vs[36];
        for (int w = 0; w < 36; w++) {
            us[w] = (int)(next_random(&seed) % d);
            vs[w] = (int)(next_random(&seed) % d);
        }
        int count = solve(us, vs, 36);
        check = (check * 131 + count) % 1000000007;
        for (int i = 0; i < count; i++) {
            for (int c = 0; c < 26; c++) {
                check = (check * 131 + out[i][c]) % 1000000007;
            }
        }
    }
    printf("4000 queries: checksum %lld\n", check);
    return 0;
}
