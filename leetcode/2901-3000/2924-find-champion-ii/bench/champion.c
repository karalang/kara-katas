// LeetCode #2924: Find Champion II -- the bench's C mirror (see
// champion.kara).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 2924;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t find_champion(int64_t n, const int64_t *edges, int64_t m) {
    int64_t indegree[100] = {0};
    for (int64_t e = 0; e < m; e++) indegree[edges[2 * e + 1]]++;
    int64_t champion = -1;
    for (int64_t team = 0; team < n; team++) {
        if (indegree[team] == 0) {
            if (champion >= 0) return -1;
            champion = team;
        }
    }
    return champion;
}

int main(void) {
    enum { COUNT = 2000, ROUNDS = 100, N = 100 };
    const int64_t odds[4] = {1, 3, 20, 200};
    int64_t **cases = malloc(sizeof(int64_t *) * COUNT);
    int64_t *sizes = malloc(sizeof(int64_t) * COUNT);
    int64_t order[N];
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) order[i] = i;
        for (int i = N - 1; i >= 1; i--) {
            int64_t j = next_random() % (i + 1);
            int64_t t = order[i];
            order[i] = order[j];
            order[j] = t;
        }
        cases[c] = malloc(sizeof(int64_t) * N * (N - 1));
        int64_t m = 0;
        for (int a = 0; a < N; a++)
            for (int b = a + 1; b < N; b++)
                if (next_random() % odds[c % 4] == 0) {
                    cases[c][2 * m] = order[a];
                    cases[c][2 * m + 1] = order[b];
                    m++;
                }
        sizes[c] = m;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) check = (check * 31 + find_champion(N, cases[c], sizes[c]) + 1 + round) % 1000000007;
    printf("%d DAGs of %d, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    for (int c = 0; c < COUNT; c++) free(cases[c]);
    free(cases);
    free(sizes);
    return 0;
}
