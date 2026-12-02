// LeetCode #1997: First Day Where You Have Been in All the Rooms -- bench,
// the ★ arm in C
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define N 100000

static long long first_day_been_in_all_rooms(const long long *next_visit, int n) {
    long long *first = calloc(n, sizeof(long long));
    for (int i = 0; i < n - 1; i++) {
        first[i + 1] = (2 * first[i] - first[next_visit[i]] + 2 + MOD) % MOD;
    }
    long long day = first[n - 1];
    free(first);
    return day;
}

static long long seed = 1997;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static long long lists[10][N];

int main(void) {
    for (int t = 0; t < 10; t++)
        for (long long i = 0; i < N; i++) lists[t][i] = next_random() % (i + 1);
    long long check = 0;
    for (int r = 0; r < 150; r++) {
        check = (check * 31 + first_day_been_in_all_rooms(lists[check % 10], N)) % 1000000007;
    }
    printf("150 calls: checksum %lld\n", check);
    return 0;
}
