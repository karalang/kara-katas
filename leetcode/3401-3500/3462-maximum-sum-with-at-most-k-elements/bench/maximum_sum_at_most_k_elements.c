// LeetCode #3462 bench -- C: the star arm (sort each row
// descending, stream its limits[i] prefix through a
// min-heap capped at k) on 100 random 200 x 200 grids
// from the LCG, values in 0..100000, every row's limit
// 100 and k = 5000. The checksum folds in each answer.
#include <stdio.h>
#include <stdlib.h>

#define N 200
#define M 200
#define LIMIT 100
#define K 5000

static int cmp_desc(const void *a, const void *b) {
    long long x = *(const long long *)a;
    long long y = *(const long long *)b;
    if (x != y) return x < y ? 1 : -1;
    return 0;
}

static void heap_push(long long *heap, long long *size, long long v) {
    long long i = (*size)++;
    heap[i] = v;
    while (i > 0) {
        long long parent = (i - 1) / 2;
        if (heap[parent] <= heap[i]) break;
        long long tmp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = tmp;
        i = parent;
    }
}

static void heap_pop(long long *heap, long long *size) {
    heap[0] = heap[--(*size)];
    long long i = 0;
    for (;;) {
        long long left = 2 * i + 1, right = left + 1, smallest = i;
        if (left < *size && heap[left] < heap[smallest]) smallest = left;
        if (right < *size && heap[right] < heap[smallest]) smallest = right;
        if (smallest == i) break;
        long long tmp = heap[smallest];
        heap[smallest] = heap[i];
        heap[i] = tmp;
        i = smallest;
    }
}

static long long max_sum(long long grid[N][M]) {
    static long long heap[K + 1];
    long long size = 0;
    long long sorted[M];
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < M; j++) sorted[j] = grid[i][j];
        qsort(sorted, M, sizeof sorted[0], cmp_desc);
        for (int j = 0; j < LIMIT; j++) {
            heap_push(heap, &size, sorted[j]);
            if (size > K) heap_pop(heap, &size);
        }
    }
    long long total = 0;
    for (long long i = 0; i < size; i++) total += heap[i];
    return total;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long grid[N][M];
    long long seed = 3462;
    long long check = 0;
    for (int c = 0; c < 100; c++) {
        for (int i = 0; i < N; i++)
            for (int j = 0; j < M; j++)
                grid[i][j] = next_random(&seed) % 100000;
        check = (check * 131 + max_sum(grid)) % 1000000007;
    }
    printf("100 random cases: checksum %lld\n", check);
    return 0;
}
