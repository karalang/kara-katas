/* LeetCode #2323 bench -- C: the star arm (qsort both arrays,
   pair in order, largest ceil(job / worker)) on 20000 random
   cases from the LCG: 20..49 jobs of 1..1000 and as many workers
   of 1..100, drawn jobs first. */
#include <stdio.h>
#include <stdlib.h>

#define MAXN 64

static int cmp_ll(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    return (x > y) - (x < y);
}

static long long minimum_time(long long *jobs, long long *workers, int n) {
    qsort(jobs, n, sizeof(long long), cmp_ll);
    qsort(workers, n, sizeof(long long), cmp_ll);
    long long best = 0;
    for (int i = 0; i < n; i++) {
        long long days = (jobs[i] + workers[i] - 1) / workers[i];
        if (days > best) best = days;
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2323;
    long long check = 0;
    for (int c = 0; c < 20000; c++) {
        int n = (int)(20 + next_random(&seed) % 30);
        long long jobs[MAXN], workers[MAXN];
        for (int i = 0; i < n; i++) jobs[i] = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < n; i++) workers[i] = 1 + next_random(&seed) % 100;
        long long got = minimum_time(jobs, workers, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("20000 random cases: checksum %lld\n", check);
    return 0;
}
