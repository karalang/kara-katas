// LeetCode #3243 -- after each new road, a breadth-first search from
// city 0 over the roads so far, every road one unit long, gives the
// distance to city n - 1. O(q (n + q))

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CITIES 500
#define ROADS 500
#define CASES 100

/* the roads out of each city, as growable arrays */
typedef struct {
    int64_t *to;
    int64_t length, capacity;
} roads_t;

static void push(roads_t *r, int64_t v) {
    if (r->length == r->capacity) {
        r->capacity = r->capacity ? 2 * r->capacity : 4;
        r->to = realloc(r->to, sizeof(int64_t) * r->capacity);
    }
    r->to[r->length++] = v;
}

static void shortest_distance_after_queries(int64_t n, const int64_t (*queries)[2], int64_t count, int64_t *answer) {
    roads_t *roads = calloc(n, sizeof(roads_t));
    for (int64_t i = 0; i + 1 < n; i++) {
        push(&roads[i], i + 1);
    }
    int64_t *dist = malloc(sizeof(int64_t) * n);
    int64_t *queue = malloc(sizeof(int64_t) * n);
    for (int64_t k = 0; k < count; k++) {
        push(&roads[queries[k][0]], queries[k][1]);
        for (int64_t i = 0; i < n; i++) {
            dist[i] = -1;
        }
        dist[0] = 0;
        int64_t length = 1, head = 0;
        queue[0] = 0;
        while (head < length) {
            int64_t u = queue[head++];
            for (int64_t i = 0; i < roads[u].length; i++) {
                int64_t v = roads[u].to[i];
                if (dist[v] < 0) {
                    dist[v] = dist[u] + 1;
                    queue[length++] = v;
                }
            }
        }
        answer[k] = dist[n - 1];
    }
    for (int64_t i = 0; i < n; i++) {
        free(roads[i].to);
    }
    free(roads);
    free(dist);
    free(queue);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

/* roads u -> v with 2 <= v - u <= span + 1, distinct, up to count of
   them, fewer when 50 tries a road do not find them */
static int64_t random_queries(int64_t n, int64_t count, int64_t span, int64_t *seed, int64_t (*queries)[2]) {
    static bool seen[CITIES][CITIES];
    memset(seen, 0, sizeof(seen));
    int64_t found = 0, tries = 0;
    while (found < count && tries < 50 * count) {
        tries++;
        int64_t u = next_random(seed) % (n - 2);
        int64_t v = u + 2 + next_random(seed) % span;
        if (v < n && !seen[u][v]) {
            seen[u][v] = true;
            queries[found][0] = u;
            queries[found][1] = v;
            found++;
        }
    }
    return found;
}

int main(void) {
    /* 100 cases of 500 cities and 500 roads, the constraints' most, each
       road of length 2 to 40; all drawn before any is answered */
    int64_t seed = 3243;
    static int64_t cases[CASES][ROADS][2];
    int64_t counts[CASES];
    for (int t = 0; t < CASES; t++) {
        counts[t] = random_queries(CITIES, ROADS, 39, &seed, cases[t]);
    }
    static int64_t answer[ROADS];
    int64_t total = 0, check = 0;
    for (int t = 0; t < CASES; t++) {
        shortest_distance_after_queries(CITIES, (const int64_t (*)[2])cases[t], counts[t], answer);
        int64_t folded = 0;
        for (int64_t k = 0; k < counts[t]; k++) {
            folded = (folded * 31 + answer[k]) % 1000000007;
        }
        total += answer[counts[t] - 1];
        check = (check * 31 + folded) % 1000000007;
    }
    printf("100 cases of 500 cities and 500 roads: last-distance sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
