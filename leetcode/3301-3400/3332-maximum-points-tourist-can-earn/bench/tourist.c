// LeetCode #3332 -- the bench in C, the ★ arm: a table by city of the
// most points with the tourist there at the start of a day, rolled
// forward one day at a time: from each city, staying earns that day's
// stay score, and moving earns the travel score to where it goes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 200
#define K 200
#define CASES 10

static int64_t max_score(int n, int k, int64_t **stay_score, int64_t **travel_score) {
    int64_t *best = calloc(n, sizeof(int64_t));
    int64_t *next = malloc(n * sizeof(int64_t));
    for (int day = 0; day < k; day++) {
        memset(next, 0, n * sizeof(int64_t));
        for (int from = 0; from < n; from++) {
            for (int to = 0; to < n; to++) {
                int64_t earned = to == from ? stay_score[day][from] : travel_score[from][to];
                int64_t v = best[from] + earned;
                if (v > next[to]) next[to] = v;
            }
        }
        int64_t *t = best;
        best = next;
        next = t;
    }
    int64_t answer = 0;
    for (int i = 0; i < n; i++)
        if (best[i] > answer) answer = best[i];
    free(best);
    free(next);
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t **table(int rows, int cols) {
    int64_t **t = malloc(rows * sizeof(int64_t *));
    for (int i = 0; i < rows; i++) t[i] = malloc(cols * sizeof(int64_t));
    return t;
}

int main(void) {
    // 10 tours of 200 cities and 200 days, the constraints' most, scores
    // from 1 to a top of 1 to 100, all drawn before any is answered
    int64_t seed = 3332;
    int64_t **stays[CASES], **travels[CASES];
    for (int c = 0; c < CASES; c++) {
        int64_t top = 1 + next_random(&seed) % 100;
        stays[c] = table(K, N);
        for (int d = 0; d < K; d++)
            for (int i = 0; i < N; i++) stays[c][d][i] = 1 + next_random(&seed) % top;
        travels[c] = table(N, N);
        for (int i = 0; i < N; i++)
            for (int j = 0; j < N; j++) travels[c][i][j] = i == j ? 0 : 1 + next_random(&seed) % top;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t score = max_score(N, K, stays[c], travels[c]);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    printf("%d tours of 200 cities and 200 days: sum %lld, checksum %lld\n", CASES, (long long)total, (long long)check);
    for (int c = 0; c < CASES; c++) {
        for (int d = 0; d < K; d++) free(stays[c][d]);
        for (int i = 0; i < N; i++) free(travels[c][i]);
        free(stays[c]);
        free(travels[c]);
    }
    return 0;
}
