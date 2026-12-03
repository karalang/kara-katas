// LeetCode #3244 -- no two new roads cross, so a road u -> v whose
// start is still on the shortest route takes every city strictly
// between u and v off it for good, and the distance is the number of
// cities left on it, less one. Each city keeps the next city on the
// route; a road walks that chain from u to v, marking each city it
// passes as gone. Every city goes at most once. O(n + q)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CASES 60
#define CITIES 50000

static int64_t seed = 3244;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

typedef struct {
    int64_t (*roads)[2];
    int64_t len;
} Queries;

static int64_t *shortest_distance_after_queries(int64_t n, Queries q) {
    // next[i]: the city after i on the route, or -1 once i is off it
    int64_t *next = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) next[i] = i + 1;
    int64_t left = n;
    int64_t *answer = malloc(sizeof(int64_t) * q.len);
    for (int64_t k = 0; k < q.len; k++) {
        int64_t u = q.roads[k][0], v = q.roads[k][1];
        if (next[u] >= 0 && next[u] < v) {
            int64_t i = next[u];
            while (i < v) {
                int64_t after = next[i];
                next[i] = -1;
                left--;
                i = after;
            }
            next[u] = v;
        }
        answer[k] = left - 1;
    }
    free(next);
    return answer;
}

static Queries split_roads(int64_t n) {
    // the span 0 .. n - 1 cut at a random city, and each part cut again
    // until it is shorter than 2; each part of length 2 or more is a
    // road on a coin flip, so no two cross; then shuffled
    Queries q;
    q.roads = malloc(sizeof(int64_t[2]) * n);
    q.len = 0;
    int64_t (*stack)[2] = malloc(sizeof(int64_t[2]) * (n + 1));
    int64_t top = 0;
    stack[top][0] = 0;
    stack[top][1] = n - 1;
    top++;
    while (top > 0) {
        top--;
        int64_t lo = stack[top][0], hi = stack[top][1];
        if (hi - lo >= 2) {
            if (next_random() % 2 == 0) {
                q.roads[q.len][0] = lo;
                q.roads[q.len][1] = hi;
                q.len++;
            }
            int64_t mid = lo + 1 + next_random() % (hi - lo - 1);
            stack[top][0] = lo;
            stack[top][1] = mid;
            top++;
            stack[top][0] = mid;
            stack[top][1] = hi;
            top++;
        }
    }
    free(stack);
    for (int64_t i = q.len - 1; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        int64_t a = q.roads[i][0], b = q.roads[i][1];
        q.roads[i][0] = q.roads[j][0];
        q.roads[i][1] = q.roads[j][1];
        q.roads[j][0] = a;
        q.roads[j][1] = b;
    }
    return q;
}

int main(void) {
    // 60 cases of 50000 cities, the roads of a random nested split, all
    // drawn before any is answered
    Queries cases[CASES];
    for (int c = 0; c < CASES; c++) cases[c] = split_roads(CITIES);
    int64_t total = 0, check = 0, roads = 0;
    for (int c = 0; c < CASES; c++) {
        roads += cases[c].len;
        int64_t *answer = shortest_distance_after_queries(CITIES, cases[c]);
        int64_t folded = 0;
        for (int64_t k = 0; k < cases[c].len; k++) folded = (folded * 31 + answer[k]) % 1000000007;
        total += answer[cases[c].len - 1];
        check = (check * 31 + folded) % 1000000007;
        free(answer);
        free(cases[c].roads);
    }
    printf("60 cases of 50000 cities, %lld roads: last-distance sum %lld, checksum %lld\n", (long long)roads,
           (long long)total, (long long)check);
    return 0;
}
