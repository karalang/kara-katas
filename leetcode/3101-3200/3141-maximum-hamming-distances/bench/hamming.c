// LeetCode #3141 -- the ★ arm in C: m less the fewest bit flips from
// each value to the complement of some value, found by one breadth-first
// search over all 2^m masks from every complement at once.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 100000

static void max_hamming_distances(const int64_t *nums, int n, int64_t m, int64_t *out) {
    int64_t size = (int64_t)1 << m;
    int64_t full = size - 1;
    int64_t *flips = malloc(sizeof(int64_t) * size);
    int64_t *queue = malloc(sizeof(int64_t) * size);
    for (int64_t i = 0; i < size; i++) flips[i] = -1;
    int64_t tail = 0;
    for (int i = 0; i < n; i++) {
        int64_t target = nums[i] ^ full;
        if (flips[target] == -1) {
            flips[target] = 0;
            queue[tail++] = target;
        }
    }
    int64_t head = 0;
    while (head < tail) {
        int64_t mask = queue[head++];
        for (int64_t bit = 0; bit < m; bit++) {
            int64_t next = mask ^ ((int64_t)1 << bit);
            if (flips[next] == -1) {
                flips[next] = flips[mask] + 1;
                queue[tail++] = next;
            }
        }
    }
    for (int i = 0; i < n; i++) out[i] = m - flips[nums[i]];
    free(flips);
    free(queue);
}

static int64_t seed = 3141;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t cases[4][N];
    static int64_t out[N];
    for (int w = 0; w < 4; w++) {
        int64_t width = 14 + w;
        for (int i = 0; i < N; i++) {
            int64_t a = next_random();
            int64_t b = next_random();
            cases[w][i] = (a * 32768 + b) % ((int64_t)1 << width);
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 6; r++) {
        for (int w = 0; w < 4; w++) {
            max_hamming_distances(cases[w], N, 17, out);
            for (int i = 0; i < N; i++) check = (check * 31 + out[i]) % 1000000007;
        }
    }
    printf("4 arrays of 100000 values of 17 bits, 6 rounds: checksum %lld\n", (long long)check);
    return 0;
}
