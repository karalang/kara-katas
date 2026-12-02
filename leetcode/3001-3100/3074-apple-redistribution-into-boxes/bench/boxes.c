// LeetCode #3074 bench -- the ★ arm: the capacities sorted largest
// first and taken until they hold every apple.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int desc(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x < y) - (x > y);
}

static long long minimum_boxes(const long long *apple, const long long *capacity, int n, int m, long long *boxes) {
    long long left = 0;
    for (int i = 0; i < n; i++) left += apple[i];
    memcpy(boxes, capacity, sizeof(long long) * m);
    qsort(boxes, m, sizeof(long long), desc);
    long long used = 0;
    for (int i = 0; i < m; i++) {
        if (left <= 0) break;
        left -= boxes[i];
        used++;
    }
    return used;
}

int main(void) {
    int count = 40, size = 100000, rounds = 8;
    long long seed = 3074;
    long long *apples = malloc(sizeof(long long) * count * size);
    long long *caps = malloc(sizeof(long long) * count * size);
    long long *boxes = malloc(sizeof(long long) * size);
    for (int c = 0; c < count; c++) {
        for (int i = 0; i < size; i++) apples[(long long)c * size + i] = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < size; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            caps[(long long)c * size + i] = 1 + (hi * 32768 + lo) % 1000000;
        }
    }
    long long check = 0;
    for (int round = 0; round < rounds; round++)
        for (int c = 0; c < count; c++)
            check = (check * 31 + minimum_boxes(apples + (long long)c * size, caps + (long long)c * size, size, size, boxes) + round) % 1000000007;
    printf("%d cases of %d packs and boxes, %d rounds: checksum %lld\n", count, size, rounds, check);
    free(apples);
    free(caps);
    free(boxes);
    return 0;
}
