#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

#define N 100000

static void can_see_persons_count(const int64_t *heights, int64_t n, int64_t *seen, int64_t *stack) {
    int64_t sp = 0;
    for (int64_t i = n - 1; i >= 0; i--) {
        seen[i] = 0;
        while (sp > 0 && stack[sp - 1] <= heights[i]) {
            sp--;
            seen[i]++;
        }
        if (sp > 0) seen[i]++;
        stack[sp++] = heights[i];
    }
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1944;
    static int64_t queues[10][N];
    for (int q = 0; q < 10; q++) {
        for (int64_t i = 0; i < N; i++) queues[q][i] = i + 1;
        for (int64_t i = N - 1; i >= 1; i--) {
            int64_t a = next_random(&seed);
            int64_t b = next_random(&seed);
            int64_t j = (a * 32768 + b) % (i + 1);
            int64_t t = queues[q][i]; queues[q][i] = queues[q][j]; queues[q][j] = t;
        }
    }
    int64_t *seen = malloc(sizeof(int64_t) * N), *stack = malloc(sizeof(int64_t) * N);
    int64_t check = 0;
    for (int c = 0; c < 200; c++) {
        can_see_persons_count(queues[check % 10], N, seen, stack);
        for (int64_t i = 0; i < N; i++) check = (check * 31 + seen[i] + 1) % 1000000007;
    }
    printf("200 calls: checksum %lld\n", (long long)check);
    free(seen); free(stack);
    return 0;
}
