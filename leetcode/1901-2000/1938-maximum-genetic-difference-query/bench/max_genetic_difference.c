#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

#define BITS 18
#define N 100000
#define Q 30000

static int64_t *next_ = NULL, *count_ = NULL;
static int64_t nodes = 0, cap = 0;

static int64_t new_node(void) {
    if (nodes == cap) {
        cap = cap ? cap * 2 : 1024;
        next_ = realloc(next_, sizeof(int64_t) * 2 * cap);
        count_ = realloc(count_, sizeof(int64_t) * cap);
    }
    next_[2 * nodes] = next_[2 * nodes + 1] = 0;
    count_[nodes] = 0;
    return nodes++;
}

/* children and queries as counted lists in CSR form */
static void max_genetic_difference(const int64_t *parents, int64_t n, const int64_t *queries, int64_t q, int64_t *answers) {
    int64_t *cstart = calloc(n + 1, sizeof(int64_t)), *clist = malloc(sizeof(int64_t) * n);
    int64_t *qstart = calloc(n + 1, sizeof(int64_t)), *qlist = malloc(sizeof(int64_t) * q);
    int64_t root = 0;
    for (int64_t i = 0; i < n; i++) {
        if (parents[i] == -1) root = i; else cstart[parents[i] + 1]++;
    }
    for (int64_t i = 0; i < q; i++) qstart[queries[2 * i] + 1]++;
    for (int64_t i = 0; i < n; i++) { cstart[i + 1] += cstart[i]; qstart[i + 1] += qstart[i]; }
    int64_t *cfill = malloc(sizeof(int64_t) * n), *qfill = malloc(sizeof(int64_t) * n);
    for (int64_t i = 0; i < n; i++) { cfill[i] = cstart[i]; qfill[i] = qstart[i]; }
    for (int64_t i = 0; i < n; i++) if (parents[i] != -1) clist[cfill[parents[i]]++] = i;
    for (int64_t i = 0; i < q; i++) qlist[qfill[queries[2 * i]]++] = i;
    nodes = 0;
    new_node();
    int64_t *stack = malloc(sizeof(int64_t) * 2 * (n + 1));
    int64_t sp = 0;
    stack[sp++] = root * 2 + 1;
    while (sp > 0) {
        int64_t top = stack[--sp];
        int64_t node = top / 2, entering = top % 2;
        int64_t delta = entering ? 1 : -1;
        int64_t t = 0;
        count_[0] += delta;
        for (int b = BITS - 1; b >= 0; b--) {
            int64_t bit = (node >> b) & 1;
            if (next_[2 * t + bit] == 0) {
                int64_t m = new_node();
                next_[2 * t + bit] = m;
            }
            t = next_[2 * t + bit];
            count_[t] += delta;
        }
        if (!entering) continue;
        for (int64_t k = qstart[node]; k < qstart[node + 1]; k++) {
            int64_t qi = qlist[k], val = queries[2 * qi + 1];
            int64_t u = 0, best = 0;
            for (int b = BITS - 1; b >= 0; b--) {
                int64_t want = 1 - ((val >> b) & 1);
                int64_t other = next_[2 * u + want];
                if (other != 0 && count_[other] > 0) { best |= (int64_t)1 << b; u = other; }
                else u = next_[2 * u + 1 - want];
            }
            answers[qi] = best;
        }
        stack[sp++] = node * 2;
        for (int64_t k = cstart[node]; k < cstart[node + 1]; k++) stack[sp++] = clist[k] * 2 + 1;
    }
    free(cstart); free(clist); free(qstart); free(qlist); free(cfill); free(qfill); free(stack);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t two(int64_t *seed) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return a * 32768 + b;
}

int main(void) {
    int64_t seed = 1938;
    int64_t *label = malloc(sizeof(int64_t) * N), *parents = malloc(sizeof(int64_t) * N);
    for (int64_t i = 0; i < N; i++) { label[i] = i; parents[i] = -1; }
    for (int64_t i = N - 1; i >= 1; i--) {
        int64_t j = two(&seed) % (i + 1);
        int64_t s = label[i]; label[i] = label[j]; label[j] = s;
    }
    for (int64_t i = 1; i < N; i++) parents[label[i]] = label[two(&seed) % i];
    int64_t *sets = malloc(sizeof(int64_t) * 10 * Q * 2);
    for (int s = 0; s < 10; s++)
        for (int64_t i = 0; i < Q; i++) {
            int64_t node = two(&seed) % N;
            int64_t val = two(&seed) % 200001;
            sets[(int64_t)s * Q * 2 + 2 * i] = node;
            sets[(int64_t)s * Q * 2 + 2 * i + 1] = val;
        }
    int64_t *answers = malloc(sizeof(int64_t) * Q);
    int64_t check = 0;
    for (int c = 0; c < 20; c++) {
        max_genetic_difference(parents, N, sets + (check % 10) * Q * 2, Q, answers);
        for (int64_t i = 0; i < Q; i++) check = (check * 31 + answers[i] + 1) % 1000000007;
    }
    printf("20 calls: checksum %lld\n", (long long)check);
    return 0;
}
