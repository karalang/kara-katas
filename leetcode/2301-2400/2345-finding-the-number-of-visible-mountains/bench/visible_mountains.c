/* LeetCode #2345 bench -- C: the star arm (base intervals
   sorted by left edge ascending, right edge descending, a stack
   of furthest-reaching right edges deciding visibility) on 100
   cases of 5000 peaks from the LCG, x and y in 1..20000. */
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long left;
    long long neg_right;
} Interval;

static int interval_cmp(const void *a, const void *b) {
    const Interval *x = a;
    const Interval *y = b;
    if (x->left != y->left) return x->left < y->left ? -1 : 1;
    if (x->neg_right != y->neg_right) return x->neg_right < y->neg_right ? -1 : 1;
    return 0;
}

static long long visible_mountains(long long peaks[][2], long long n) {
    Interval intervals[5000];
    for (long long i = 0; i < n; i++) {
        intervals[i].left = peaks[i][0] - peaks[i][1];
        intervals[i].neg_right = -(peaks[i][0] + peaks[i][1]);
    }
    qsort(intervals, n, sizeof(Interval), interval_cmp);
    long long stack[5000];
    long long top = 0;
    long long count = 0;
    for (long long i = 0; i < n; i++) {
        long long right = -intervals[i].neg_right;
        int duplicate =
            (i + 1 < n && intervals[i + 1].left == intervals[i].left &&
             intervals[i + 1].neg_right == intervals[i].neg_right) ||
            (i > 0 && intervals[i - 1].left == intervals[i].left &&
             intervals[i - 1].neg_right == intervals[i].neg_right);
        if (top == 0 || right > stack[top - 1]) {
            stack[top++] = right;
            if (!duplicate) count++;
        }
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2345;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        long long peaks[5000][2];
        for (int i = 0; i < 5000; i++) {
            peaks[i][0] = 1 + next_random(&seed) % 20000;
            peaks[i][1] = 1 + next_random(&seed) % 20000;
        }
        long long got = visible_mountains(peaks, 5000);
        check = (check * 131 + got) % 1000000007;
    }
    printf("100 cases of 5000 peaks: checksum %lld\n", check);
    return 0;
}
