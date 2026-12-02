// LeetCode #2910: Minimum Number of Groups to Create a Valid Assignment
// -- the bench's C mirror (see groups.kara). The counts live in an
// open-addressing hash table, as the Kāra `Map` keeps them in a hash
// table; the values are walked in slot order.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 2910;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

enum { SLOTS = 1 << 18 };
static int64_t keys[SLOTS], counts[SLOTS];
static char used[SLOTS];

static int64_t min_groups_for_valid_assignment(const int64_t *balls, int64_t n) {
    memset(used, 0, sizeof used);
    for (int64_t i = 0; i < n; i++) {
        uint64_t h = (uint64_t)balls[i] * 0x9E3779B97F4A7C15ull >> 46;
        while (used[h] && keys[h] != balls[i]) h = (h + 1) & (SLOTS - 1);
        if (!used[h]) {
            used[h] = 1;
            keys[h] = balls[i];
            counts[h] = 0;
        }
        counts[h]++;
    }
    int64_t smallest = INT64_MAX;
    for (int64_t h = 0; h < SLOTS; h++)
        if (used[h] && counts[h] < smallest) smallest = counts[h];
    for (int64_t k = smallest; k >= 1; k--) {
        int64_t groups = 0, fits = 1;
        for (int64_t h = 0; h < SLOTS && fits; h++) {
            if (!used[h]) continue;
            int64_t f = counts[h], g = (f + k) / (k + 1);
            if (g * k > f) fits = 0;
            else groups += g;
        }
        if (fits) return groups;
    }
    return 0;
}

int main(void) {
    enum { COUNT = 100, ROUNDS = 3, N = 100000 };
    int64_t *cases = malloc(sizeof(int64_t) * COUNT * N);
    for (int c = 0; c < COUNT; c++) {
        int64_t values = 1 + next_random() % 1000;
        for (int i = 0; i < N; i++) {
            int64_t r = next_random() % values;
            cases[(int64_t)c * N + i] = (r * r / values) * 7919 % 1000000000 + 1;
        }
    }
    int64_t total = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t groups = min_groups_for_valid_assignment(cases + (int64_t)c * N, N);
            total += groups;
            check = (check * 31 + groups + round) % 1000000007;
        }
    printf("%d cases of %d, %d rounds: groups total %lld, checksum %lld\n", COUNT, N, ROUNDS, (long long)total, (long long)check);
    free(cases);
    return 0;
}
