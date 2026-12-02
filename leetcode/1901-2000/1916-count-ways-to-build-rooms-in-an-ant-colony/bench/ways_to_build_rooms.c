// LeetCode #1916: Count Ways to Build Rooms in an Ant Colony --
// the bench in C: the ★ arm over 200 calls, as ways_to_build_rooms.kara.
// Each room's children are kept as a run of one array, found by counting
// them first, as C has no growable list.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL

static int64_t power(int64_t base, int64_t exp) {
    int64_t result = 1, b = base % MOD, e = exp;
    while (e > 0) {
        if (e % 2 == 1) result = result * b % MOD;
        b = b * b % MOD;
        e /= 2;
    }
    return result;
}

static int64_t ways_to_build_rooms(const int64_t *prev_room, int n) {
    int64_t *size = malloc(n * sizeof *size);
    int *start = calloc(n + 1, sizeof *start), *kids = malloc(n * sizeof *kids);
    int *fill = malloc(n * sizeof *fill), *order = malloc(n * sizeof *order);
    for (int v = 0; v < n; v++) size[v] = 1;
    for (int v = 1; v < n; v++) start[prev_room[v] + 1]++;
    for (int v = 0; v < n; v++) start[v + 1] += start[v];
    for (int v = 0; v < n; v++) fill[v] = start[v];
    for (int v = 1; v < n; v++) kids[fill[prev_room[v]]++] = v;
    int len = 1, at = 0;
    order[0] = 0;
    while (at < len) {
        int v = order[at++];
        for (int k = start[v]; k < start[v + 1]; k++) order[len++] = kids[k];
    }
    for (int k = len - 1; k >= 0; k--) {
        int v = order[k];
        if (v != 0) size[prev_room[v]] += size[v];
    }
    int64_t product = 1, factorial = 1;
    for (int v = 0; v < n; v++) {
        product = product * size[v] % MOD;
        factorial = factorial * (v + 1) % MOD;
    }
    free(size); free(start); free(kids); free(fill); free(order);
    return factorial * power(product, MOD - 2) % MOD;
}

static int64_t seed = 1916;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void tree_of(int64_t *prev, int n) {
    int64_t *order = malloc(n * sizeof *order);
    for (int i = 0; i < n; i++) order[i] = i;
    for (int i = n - 1; i >= 2; i--) {
        int j = 1 + (int)(next_random() % i);
        int64_t t = order[i]; order[i] = order[j]; order[j] = t;
    }
    prev[0] = -1;
    for (int i = 1; i < n; i++) prev[order[i]] = order[next_random() % i];
    free(order);
}

static int64_t trees[20][100000];

int main(void) {
    for (int t = 0; t < 20; t++) tree_of(trees[t], 100000);
    int64_t check = 0;
    for (int64_t i = 0; i < 200; i++) {
        int64_t ways = ways_to_build_rooms(trees[(check + i) % 20], 100000);
        check = (check * 31 + ways) % 1000000007;
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    return 0;
}
