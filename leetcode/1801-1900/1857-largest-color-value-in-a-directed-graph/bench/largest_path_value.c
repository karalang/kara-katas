// LeetCode #1857: Largest Color Value in a Directed Graph -- the bench in C:
// the ★ arm over 20 calls on 10 graphs of 10^5 nodes of random colors and
// up to 10^5 random edges from a lower node to a higher, built once, each
// call's graph drawn from the checksum so far. Each call is handed a
// pointer to the graph, not a copy.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t largest_path_value(const char *colors, int64_t n, const int64_t (*edges)[2], int64_t m) {
    // each node's edges out, as one list grouped by node
    int64_t *start = calloc((size_t)(n + 1), sizeof(int64_t));
    int64_t *next = malloc(sizeof(int64_t) * (size_t)(m > 0 ? m : 1));
    int64_t *indegree = calloc((size_t)n, sizeof(int64_t));
    for (int64_t e = 0; e < m; e++) {
        start[edges[e][0] + 1]++;
        indegree[edges[e][1]]++;
    }
    for (int64_t v = 0; v < n; v++) start[v + 1] += start[v];
    int64_t *fill = malloc(sizeof(int64_t) * (size_t)n);
    for (int64_t v = 0; v < n; v++) fill[v] = start[v];
    for (int64_t e = 0; e < m; e++) next[fill[edges[e][0]]++] = edges[e][1];
    int64_t (*count)[26] = calloc((size_t)n, sizeof(int64_t[26]));
    int64_t *queue = malloc(sizeof(int64_t) * (size_t)n);
    int64_t head = 0, tail = 0;
    for (int64_t v = 0; v < n; v++)
        if (indegree[v] == 0) queue[tail++] = v;
    int64_t best = 0;
    while (head < tail) {
        int64_t v = queue[head++];
        int64_t c = colors[v] - 'a';
        count[v][c] += 1;
        if (count[v][c] > best) best = count[v][c];
        for (int64_t at = start[v]; at < start[v + 1]; at++) {
            int64_t w = next[at];
            for (int k = 0; k < 26; k++)
                if (count[v][k] > count[w][k]) count[w][k] = count[v][k];
            if (--indegree[w] == 0) queue[tail++] = w;
        }
    }
    int64_t seen = head;
    free(start); free(next); free(indegree); free(fill); free(count); free(queue);
    return seen < n ? -1 : best;
}

static int64_t seed = 1857;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t high = next_random();
    return high * 32768 + next_random();
}

#define N 100000
static char colors[10][N];
static int64_t edges[10][N][2];
static int64_t sizes[10];

int main(void) {
    for (int g = 0; g < 10; g++) {
        for (int v = 0; v < N; v++) colors[g][v] = (char)(97 + next_random() % 26);
        int64_t m = 0;
        for (int i = 0; i < N; i++) {
            int64_t a = wide_random() % N;
            int64_t b = wide_random() % N;
            if (a < b) { edges[g][m][0] = a; edges[g][m][1] = b; m++; }
            else if (b < a) { edges[g][m][0] = b; edges[g][m][1] = a; m++; }
        }
        sizes[g] = m;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 20; call++) {
        int64_t g = (check * 7 + call) % 10;
        check = (check * 31 + largest_path_value(colors[g], N, (const int64_t (*)[2])edges[g], sizes[g])) % 1000000007;
    }
    printf("20 calls: checksum %lld\n", (long long)check);
    return 0;
}
