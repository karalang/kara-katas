// LeetCode #3161 -- the ★ arm in C: the obstacles in order (a sorted array
// with binary search and an insertion shift standing in for the
// SortedMap) with a sentinel at 0, and a max segment tree over the line
// holding at each obstacle the gap back to the one before it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define Q 150000
#define REACH 50000

static void set_gap(int64_t *tree, int64_t size, int64_t at, int64_t gap) {
    int64_t i = at + size;
    tree[i] = gap;
    while (i > 1) {
        i /= 2;
        tree[i] = tree[2 * i] > tree[2 * i + 1] ? tree[2 * i] : tree[2 * i + 1];
    }
}

static int64_t largest_gap(const int64_t *tree, int64_t size, int64_t last) {
    int64_t lo = size, hi = last + size + 1, best = 0;
    while (lo < hi) {
        if (lo % 2 == 1) {
            if (tree[lo] > best) best = tree[lo];
            lo++;
        }
        if (hi % 2 == 1) {
            hi--;
            if (tree[hi] > best) best = tree[hi];
        }
        lo /= 2;
        hi /= 2;
    }
    return best;
}

// the number of obstacles at or below x
static int64_t upper(const int64_t *obstacles, int64_t len, int64_t x) {
    int64_t lo = 0, hi = len;
    while (lo < hi) {
        int64_t mid = (lo + hi) / 2;
        if (obstacles[mid] <= x) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

static int get_results(int64_t (*queries)[3], int q, unsigned char *answer) {
    int64_t reach = 0;
    for (int k = 0; k < q; k++)
        if (queries[k][1] > reach) reach = queries[k][1];
    int64_t size = 1;
    while (size <= reach) size *= 2;
    int64_t *tree = calloc(2 * size, sizeof(int64_t));
    int64_t *obstacles = malloc(sizeof(int64_t) * (q + 1));
    int64_t len = 1;
    obstacles[0] = 0;
    int out = 0;
    for (int k = 0; k < q; k++) {
        int64_t x = queries[k][1];
        int64_t at = upper(obstacles, len, x);
        int64_t prev = obstacles[at - 1];
        if (queries[k][0] == 1) {
            set_gap(tree, size, x, x - prev);
            if (at < len) set_gap(tree, size, obstacles[at], obstacles[at] - x);
            memmove(obstacles + at + 1, obstacles + at, sizeof(int64_t) * (len - at));
            obstacles[at] = x;
            len++;
        } else {
            int64_t best = largest_gap(tree, size, prev);
            if (x - prev > best) best = x - prev;
            answer[out++] = best >= queries[k][2];
        }
    }
    free(tree);
    free(obstacles);
    return out;
}

static int64_t seed = 3161;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t draw(int64_t top) {
    int64_t a = next_random();
    int64_t b = next_random();
    return (a * 32768 + b) % top;
}

static void queries_for(int64_t (*queries)[3], int q, int64_t reach, int64_t builds, int64_t widest) {
    static int64_t free_places[REACH];
    int64_t len = reach;
    for (int64_t i = 0; i < reach; i++) free_places[i] = i + 1;
    for (int64_t i = len - 1; i >= 1; i--) {
        int64_t j = draw(i + 1);
        int64_t t = free_places[i];
        free_places[i] = free_places[j];
        free_places[j] = t;
    }
    for (int k = 0; k < q; k++) {
        if (k > 0 && len > 0 && draw(builds) == 0) {
            queries[k][0] = 1;
            queries[k][1] = free_places[--len];
        } else {
            queries[k][0] = 2;
            queries[k][1] = 1 + draw(reach);
            queries[k][2] = 1 + draw(widest);
        }
    }
}

int main(void) {
    static int64_t cases[4][Q][3];
    static unsigned char answer[Q];
    static const int64_t builds[4] = {3, 4, 8, 40};
    static const int64_t widest[4] = {50000, 1000, 100, 10};
    for (int c = 0; c < 4; c++) queries_for(cases[c], Q, REACH, builds[c], widest[c]);
    int64_t fit = 0, check = 0;
    for (int c = 0; c < 4; c++) {
        int n = get_results(cases[c], Q, answer);
        for (int i = 0; i < n; i++)
            if (answer[i]) {
                fit++;
                check = (check * 31 + i + 1) % 1000000007;
            }
    }
    printf("4 runs of 150000 queries: %lld fit, checksum %lld\n", (long long)fit, (long long)check);
    return 0;
}
