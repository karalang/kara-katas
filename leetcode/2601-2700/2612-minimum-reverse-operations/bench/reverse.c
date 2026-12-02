// LeetCode #2612: Minimum Reverse Operations -- in C, benched with the
// jump pointer arm, the same algorithm as reverse.kara (the queue an
// array of n), and the same workload.

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t find(int64_t *next, int64_t i) {
    int64_t root = i;
    while (next[root] != root) root = next[root];
    while (next[i] != root) {
        int64_t after = next[i];
        next[i] = root;
        i = after;
    }
    return root;
}

static void min_reverse_operations(int64_t n, int64_t p, const int64_t *banned, int64_t nb, int64_t k, int64_t *steps) {
    int64_t *next = malloc((n + 2) * sizeof(int64_t));
    int64_t *queue = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n + 2; i++) next[i] = i;
    for (int64_t b = 0; b < nb; b++) next[banned[b]] = banned[b] + 2;
    next[p] = p + 2;
    for (int64_t i = 0; i < n; i++) steps[i] = -1;
    steps[p] = 0;
    int64_t head = 0, tail = 0;
    queue[tail++] = p;
    while (head < tail) {
        int64_t pos = queue[head++];
        int64_t first = pos - k + 1 > 0 ? pos - k + 1 : 0;
        int64_t last = pos < n - k ? pos : n - k;
        int64_t low = 2 * first + k - 1 - pos;
        int64_t high = 2 * last + k - 1 - pos;
        int64_t j = find(next, low);
        while (j <= high) {
            steps[j] = steps[pos] + 1;
            queue[tail++] = j;
            next[j] = j + 2;
            j = find(next, j);
        }
    }
    free(next);
    free(queue);
}

static int64_t seed = 2612;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide(void) {
    int64_t hi = next_random();
    return hi * 32768 + next_random();
}

int main(void) {
    const int64_t n = 100000;
    bool *is_banned = malloc(n * sizeof(bool));
    int64_t *banned = malloc(n * sizeof(int64_t));
    int64_t *steps = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) is_banned[i] = next_random() % 8 == 0;
    int64_t check = 0;
    for (int64_t pass = 0; pass < 40; pass++) {
        for (int r = 0; r < 10; r++) {
            int64_t i = wide() % n;
            is_banned[i] = !is_banned[i];
        }
        int64_t p = wide() % n;
        is_banned[p] = false;
        int64_t k = wide() % n + 1;
        int64_t nb = 0;
        for (int64_t i = 0; i < n; i++)
            if (is_banned[i]) banned[nb++] = i;
        min_reverse_operations(n, p, banned, nb, k, steps);
        int64_t total = 0;
        for (int64_t i = 0; i < n; i++) total += steps[i] + 1;
        check = (check * 31 + total % 1000000007 + pass) % 1000000007;
    }
    printf("40 passes over 100000 places: checksum %lld\n", (long long)check);
    free(is_banned);
    free(banned);
    free(steps);
    return 0;
}
