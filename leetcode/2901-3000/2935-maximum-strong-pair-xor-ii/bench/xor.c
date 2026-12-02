// LeetCode #2935 bench -- mirror of xor.kara: the sorted numbers' window
// held in a 20-bit binary trie with counts.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BITS 20
#define N 50000

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t child[N * BITS + 1][2];
static int64_t count[N * BITS + 1];

static int64_t maximum_strong_pair_xor(const int64_t *nums, int n) {
    int64_t *s = malloc(sizeof(int64_t) * n);
    memcpy(s, nums, sizeof(int64_t) * n);
    qsort(s, n, sizeof(int64_t), cmp);
    int64_t nodes = 1;
    child[0][0] = child[0][1] = 0;
    count[0] = 0;
    int64_t best = 0;
    int left = 0;
    for (int j = 0; j < n; j++) {
        int64_t node = 0;
        for (int b = BITS - 1; b >= 0; b--) {
            int bit = (s[j] >> b) & 1;
            if (child[node][bit] == 0) {
                child[nodes][0] = child[nodes][1] = 0;
                count[nodes] = 0;
                child[node][bit] = nodes++;
            }
            node = child[node][bit];
            count[node] += 1;
        }
        while (2 * s[left] < s[j]) {
            node = 0;
            for (int b = BITS - 1; b >= 0; b--) {
                node = child[node][(s[left] >> b) & 1];
                count[node] -= 1;
            }
            left++;
        }
        node = 0;
        int64_t got = 0;
        for (int b = BITS - 1; b >= 0; b--) {
            int want = 1 - ((s[j] >> b) & 1);
            int64_t next = child[node][want];
            if (next != 0 && count[next] > 0) {
                got |= (int64_t)1 << b;
                node = next;
            } else {
                node = child[node][1 - want];
            }
        }
        if (got > best) best = got;
    }
    free(s);
    return best;
}

static int64_t seed = 2935;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    int count_ = 40, rounds = 2;
    int64_t *cases = malloc(sizeof(int64_t) * count_ * N);
    for (int c = 0; c < count_; c++)
        for (int i = 0; i < N; i++) {
            int64_t a = next_random();
            int64_t b = next_random();
            cases[(int64_t)c * N + i] = 1 + (a * 32768 + b) % 1048575;
        }
    int64_t check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count_; c++)
            check = (check * 31 + maximum_strong_pair_xor(cases + (int64_t)c * N, N) + round) % 1000000007;
    printf("%d arrays of 50000, %d rounds: checksum %lld\n", count_, rounds, (long long)check);
    free(cases);
    return 0;
}
