// LeetCode #3067 -- the bench twin of servers.kara in C: the adjacency
// in compressed rows, the walk on an explicit stack.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

struct frame {
    int64_t v, parent, dist;
};

static void count_pairs(const int64_t *edges, int64_t m, int64_t signal_speed, int64_t *answer) {
    int64_t n = m + 1;
    int64_t *start = calloc(n + 1, sizeof *start);
    int64_t *to = malloc(sizeof *to * 2 * m);
    int64_t *wt = malloc(sizeof *wt * 2 * m);
    for (int64_t i = 0; i < m; i++) {
        start[edges[3 * i] + 1]++;
        start[edges[3 * i + 1] + 1]++;
    }
    for (int64_t v = 0; v < n; v++) {
        start[v + 1] += start[v];
    }
    int64_t *fill = malloc(sizeof *fill * n);
    for (int64_t v = 0; v < n; v++) {
        fill[v] = start[v];
    }
    for (int64_t i = 0; i < m; i++) {
        int64_t a = edges[3 * i], b = edges[3 * i + 1], w = edges[3 * i + 2];
        to[fill[a]] = b;
        wt[fill[a]++] = w;
        to[fill[b]] = a;
        wt[fill[b]++] = w;
    }
    struct frame *stack = malloc(sizeof *stack * n);
    for (int64_t c = 0; c < n; c++) {
        int64_t before = 0;
        answer[c] = 0;
        for (int64_t j = start[c]; j < start[c + 1]; j++) {
            int64_t count = 0, top = 0;
            stack[top++] = (struct frame){to[j], c, wt[j]};
            while (top > 0) {
                struct frame f = stack[--top];
                if (f.dist % signal_speed == 0) {
                    count++;
                }
                for (int64_t k = start[f.v]; k < start[f.v + 1]; k++) {
                    if (to[k] != f.parent) {
                        stack[top++] = (struct frame){to[k], f.v, f.dist + wt[k]};
                    }
                }
            }
            answer[c] += before * count;
            before += count;
        }
    }
    free(start);
    free(to);
    free(wt);
    free(fill);
    free(stack);
}

static int64_t seed = 3067;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 20, size = 1000, rounds = 2;
    int64_t *trees = malloc(sizeof *trees * count * (size - 1) * 3);
    for (int64_t t = 0; t < count; t++) {
        int64_t *e = trees + t * (size - 1) * 3;
        for (int64_t v = 1; v < size; v++) {
            int64_t u = next_random() % v;
            int64_t w = 1 + next_random() % 1000;
            e[3 * (v - 1)] = u;
            e[3 * (v - 1) + 1] = v;
            e[3 * (v - 1) + 2] = w;
        }
    }
    int64_t *answer = malloc(sizeof *answer * size);
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t t = 0; t < count; t++) {
            count_pairs(trees + t * (size - 1) * 3, size - 1, 2 + round, answer);
            for (int64_t v = 0; v < size; v++) {
                check = (check * 31 + answer[v]) % 1000000007;
            }
        }
    }
    printf("%lld trees of %lld servers, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)rounds, (long long)check);
    free(trees);
    free(answer);
    return 0;
}
