// LeetCode #1964 bench: ten lists of 10^5 random heights of 1 to 10^7
// drawn once; then 50 calls of the ★ arm, each on the list the checksum so
// far picks, the answer folded into the checksum.

#include <stdio.h>
#include <stdlib.h>

// the answer written into `answer`; `tails` is scratch of the same length
static void longest_obstacle_course_at_each_position(const long long *obstacles, long long n, long long *answer, long long *tails) {
    // `tails[k]` is the smallest last height of a course of `k + 1`
    // obstacles so far; each obstacle goes after the courses whose last
    // height is at most its own, found by a binary search for the first
    // tail above it, which it replaces or which it adds
    long long len = 0;
    for (long long i = 0; i < n; i++) {
        long long x = obstacles[i];
        long long lo = 0, hi = len;
        while (lo < hi) {
            long long mid = (lo + hi) / 2;
            if (tails[mid] <= x) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        tails[lo] = x;
        if (lo == len) len++;
        answer[i] = lo + 1;
    }
}

static long long seed = 1964;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    enum { N = 100000 };
    long long *lists[10];
    for (int k = 0; k < 10; k++) {
        lists[k] = malloc(N * sizeof(long long));
        for (int i = 0; i < N; i++) {
            long long hi = next_random();
            lists[k][i] = 1 + (hi * 32768 + next_random()) % 10000000;
        }
    }
    long long check = 0;
    for (int r = 0; r < 50; r++) {
        long long *answer = malloc(N * sizeof(long long));
        long long *tails = malloc(N * sizeof(long long));
        longest_obstacle_course_at_each_position(lists[check % 10], N, answer, tails);
        for (int i = 0; i < N; i++) check = (check * 31 + answer[i]) % 1000000007;
        free(answer);
        free(tails);
    }
    printf("50 calls: checksum %lld\n", check);
    for (int k = 0; k < 10; k++) free(lists[k]);
    return 0;
}
