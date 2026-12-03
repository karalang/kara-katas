// LeetCode #3288 -- the bench, in C, the same as path.kara: the points
// below and left of point k and those above and right of it, each
// reduced to its longest increasing subsequence by patience sorting on y
// after a sort by x with ties by y falling; the answer is the two plus
// one.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t x, y;
} point;

static int by_x_then_y_falling(const void *a, const void *b) {
    const point *p = a, *q = b;
    if (p->x != q->x) return p->x < q->x ? -1 : 1;
    if (p->y != q->y) return p->y > q->y ? -1 : 1;
    return 0;
}

static int64_t longest_chain(point *points, size_t n, int64_t *tails) {
    qsort(points, n, sizeof(point), by_x_then_y_falling);
    size_t length = 0;
    for (size_t i = 0; i < n; i++) {
        int64_t y = points[i].y;
        size_t low = 0, high = length;
        while (low < high) {
            size_t middle = low + (high - low) / 2;
            if (tails[middle] < y) low = middle + 1;
            else high = middle;
        }
        tails[low] = y;
        if (low == length) length++;
    }
    return (int64_t)length;
}

static int64_t max_path_length(const point *coordinates, size_t n, size_t k) {
    int64_t kx = coordinates[k].x, ky = coordinates[k].y;
    point *before = malloc(n * sizeof(point)), *after = malloc(n * sizeof(point));
    int64_t *tails = malloc(n * sizeof(int64_t));
    size_t nb = 0, na = 0;
    for (size_t i = 0; i < n; i++) {
        int64_t x = coordinates[i].x, y = coordinates[i].y;
        if (x < kx && y < ky) before[nb++] = coordinates[i];
        else if (x > kx && y > ky) after[na++] = coordinates[i];
    }
    int64_t answer = longest_chain(before, nb, tails) + 1 + longest_chain(after, na, tails);
    free(tails);
    free(after);
    free(before);
    return answer;
}

static int64_t seed;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 10 sets of 100000 points, the constraints' most: x distinct by
    // construction and out of order, y up to 10^9, each asked for 8 k
    // drawn among them, all drawn before any is answered
    enum { N = 100000 };
    seed = 3288;
    point *sets[10];
    size_t ks[10][8];
    for (int s = 0; s < 10; s++) {
        sets[s] = malloc(N * sizeof(point));
        for (int64_t i = 0; i < N; i++) {
            int64_t x = (i * 7919) % 100000 * 10000 + next_random() % 10000;
            int64_t high = next_random();
            int64_t low = next_random();
            sets[s][i].x = x;
            sets[s][i].y = (high * 32768 + low) % 1000000000;
        }
        for (int j = 0; j < 8; j++) ks[s][j] = (size_t)(next_random() % 100000);
    }
    int64_t total = 0, check = 0;
    for (int s = 0; s < 10; s++) {
        for (int j = 0; j < 8; j++) {
            int64_t length = max_path_length(sets[s], N, ks[s][j]);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
        free(sets[s]);
    }
    printf("10 sets of 100000 points, 8 k each: length sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
