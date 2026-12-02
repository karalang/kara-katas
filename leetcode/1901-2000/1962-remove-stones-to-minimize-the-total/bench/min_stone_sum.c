// LeetCode #1962 bench: ten lists of 10^5 random piles of 1 to 10^4
// stones built once, then 50 calls of the ★ arm, each on the list the
// checksum so far picks with 10^5 operations.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define N 100000

// a binary max-heap in an array
static void sift_down(int64_t *h, int64_t n, int64_t i) {
    for (;;) {
        int64_t l = 2 * i + 1, r = l + 1, m = i;
        if (l < n && h[l] > h[m]) m = l;
        if (r < n && h[r] > h[m]) m = r;
        if (m == i) return;
        int64_t t = h[i];
        h[i] = h[m];
        h[m] = t;
        i = m;
    }
}

static void sift_up(int64_t *h, int64_t i) {
    while (i > 0) {
        int64_t p = (i - 1) / 2;
        if (h[p] >= h[i]) return;
        int64_t t = h[i];
        h[i] = h[p];
        h[p] = t;
        i = p;
    }
}

// the largest pile halved each time, the piles kept in the heap; each turn
// pops the root and pushes what is left of it
static int64_t min_stone_sum(const int64_t *piles, int64_t n, int64_t k) {
    int64_t *h = malloc(n * sizeof(int64_t));
    memcpy(h, piles, n * sizeof(int64_t));
    for (int64_t i = n / 2 - 1; i >= 0; i--) sift_down(h, n, i);
    for (int64_t j = 0; j < k; j++) {
        int64_t top = h[0];
        h[0] = h[n - 1];
        sift_down(h, n - 1, 0);
        h[n - 1] = top - top / 2;
        sift_up(h, n - 1);
    }
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) total += h[i];
    free(h);
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1962;
    static int64_t lists[10][N];
    for (int t = 0; t < 10; t++)
        for (int i = 0; i < N; i++) lists[t][i] = 1 + next_random(&seed) % 10000;
    int64_t check = 0;
    for (int c = 0; c < 50; c++) {
        check = (check * 31 + min_stone_sum(lists[check % 10], N, 100000)) % 1000000007;
    }
    printf("50 calls: checksum %lld\n", (long long)check);
    return 0;
}
