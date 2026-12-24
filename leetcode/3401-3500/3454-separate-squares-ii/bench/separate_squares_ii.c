// LeetCode #3454 bench -- C: the star arm (sweep line over
// y-events, segment tree over compressed x-coordinates for the
// union width, exact piecewise interpolation) on 500 random
// cases from the LCG: 800..1200 squares each, x and y in
// 0..999, side in 1..200. The checksum folds in each answer
// rounded to five decimals, scaled by 10^5. The coordinate,
// event, slab and tree arrays are malloc'd per case, as the
// other implementations allocate theirs.
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long y;
    long long x1, x2;
    long long delta;
} Event;

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static int cmp_event(const void *a, const void *b) {
    const Event *x = a;
    const Event *y = b;
    if (x->y != y->y) return (x->y > y->y) - (x->y < y->y);
    if (x->x1 != y->x1) return (x->x1 > y->x1) - (x->x1 < y->x1);
    if (x->x2 != y->x2) return (x->x2 > y->x2) - (x->x2 < y->x2);
    return (x->delta > y->delta) - (x->delta < y->delta);
}

static void seg_update(long long *cnt, long long *cov, const long long *xs,
                       long long node, long long l, long long r,
                       long long ql, long long qr, long long delta) {
    if (ql <= l && r <= qr) {
        cnt[node] += delta;
    } else {
        long long mid = (l + r) / 2;
        if (ql < mid)
            seg_update(cnt, cov, xs, node * 2, l, mid, ql, qr, delta);
        if (qr > mid)
            seg_update(cnt, cov, xs, node * 2 + 1, mid, r, ql, qr, delta);
    }
    if (cnt[node] > 0) {
        cov[node] = xs[r] - xs[l];
    } else if (r - l == 1) {
        cov[node] = 0;
    } else {
        cov[node] = cov[node * 2] + cov[node * 2 + 1];
    }
}

static long long x_index(const long long *xs, long long nx, long long x) {
    long long lo = 0;
    long long hi = nx - 1;
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (xs[mid] < x) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

static double separate_squares_ii(const long long *squares, long long n) {
    long long *xs = malloc(2 * n * sizeof(long long));
    for (long long i = 0; i < n; i++) {
        xs[2 * i] = squares[3 * i];
        xs[2 * i + 1] = squares[3 * i] + squares[3 * i + 2];
    }
    qsort(xs, 2 * n, sizeof(long long), cmp_ll);
    long long nx = 0;
    for (long long i = 0; i < 2 * n; i++) {
        if (i == 0 || xs[i] != xs[nx - 1]) xs[nx++] = xs[i];
    }
    Event *events = malloc(2 * n * sizeof(Event));
    for (long long i = 0; i < n; i++) {
        long long x = squares[3 * i];
        long long y = squares[3 * i + 1];
        long long l = squares[3 * i + 2];
        long long x1 = x_index(xs, nx, x);
        long long x2 = x_index(xs, nx, x + l);
        events[2 * i] = (Event){y, x1, x2, 1};
        events[2 * i + 1] = (Event){y + l, x1, x2, -1};
    }
    qsort(events, 2 * n, sizeof(Event), cmp_event);
    long long m = nx - 1;
    long long *cnt = calloc(4 * m + 4, sizeof(long long));
    long long *cov = calloc(4 * m + 4, sizeof(long long));
    /* slabs: (bottom, top, union width) with constant width */
    long long *slabs = malloc(3 * 2 * n * sizeof(long long));
    long long nslabs = 0;
    double total = 0.0;
    long long i = 0;
    while (i < 2 * n) {
        long long y = events[i].y;
        while (i < 2 * n && events[i].y == y) {
            seg_update(cnt, cov, xs, 1, 0, m,
                       events[i].x1, events[i].x2, events[i].delta);
            i++;
        }
        if (i < 2 * n) {
            long long width = cov[1];
            long long next_y = events[i].y;
            if (width > 0 && next_y > y) {
                slabs[3 * nslabs] = y;
                slabs[3 * nslabs + 1] = next_y;
                slabs[3 * nslabs + 2] = width;
                nslabs++;
                total += (double)width * (double)(next_y - y);
            }
        }
    }
    double target = total / 2.0;
    double seen = 0.0;
    double ans = 0.0;
    for (long long s = 0; s < nslabs; s++) {
        long long y0 = slabs[3 * s];
        long long y1 = slabs[3 * s + 1];
        long long width = slabs[3 * s + 2];
        double area = (double)width * (double)(y1 - y0);
        if (seen + area >= target) {
            ans = (double)y0 + (target - seen) / (double)width;
            break;
        }
        seen += area;
    }
    free(xs);
    free(events);
    free(cnt);
    free(cov);
    free(slabs);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3454;
    long long check = 0;
    long long *squares = malloc(3 * 1200 * sizeof(long long));
    for (int c = 0; c < 500; c++) {
        long long n = 800 + next_random(&seed) % 401;
        for (long long i = 0; i < n; i++) {
            squares[3 * i] = next_random(&seed) % 1000;
            squares[3 * i + 1] = next_random(&seed) % 1000;
            squares[3 * i + 2] = 1 + next_random(&seed) % 200;
        }
        double ans = separate_squares_ii(squares, n);
        check = (check * 131 + (long long)(ans * 100000.0 + 0.5)) % 1000000007;
    }
    free(squares);
    printf("500 random cases: checksum %lld\n", check);
    return 0;
}
