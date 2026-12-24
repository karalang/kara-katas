// LeetCode #3506 bench -- C: the star arm (a
// hand-rolled binary min-heap repeatedly
// joining the two smallest finishing times
// a <= b into split_time + b) on 200 random
// cases of 10000 strains with times in
// 1..=10000 and a split time in 1..=10000
// from the LCG (seed 3506; per case the 10000
// times are drawn first, then the split time).
// Generation is inside the timed region. The
// checksum folds in each answer.
#include <stdio.h>

#define N 10000

static long long heap[N];
static int heap_len;

static void heap_push(long long v) {
    int i = heap_len++;
    heap[i] = v;
    while (i > 0) {
        int parent = (i - 1) / 2;
        if (heap[parent] <= heap[i])
            break;
        long long tmp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = tmp;
        i = parent;
    }
}

static long long heap_pop(void) {
    long long top = heap[0];
    heap[0] = heap[--heap_len];
    int i = 0;
    for (;;) {
        int left = 2 * i + 1;
        int right = left + 1;
        int smallest = i;
        if (left < heap_len && heap[left] < heap[smallest])
            smallest = left;
        if (right < heap_len && heap[right] < heap[smallest])
            smallest = right;
        if (smallest == i)
            break;
        long long tmp = heap[smallest];
        heap[smallest] = heap[i];
        heap[i] = tmp;
        i = smallest;
    }
    return top;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3506;
    long long check = 0;
    for (int c = 0; c < 200; c++) {
        heap_len = 0;
        for (int i = 0; i < N; i++)
            heap_push(1 + next_random(&seed) % 10000);
        long long split = 1 + next_random(&seed) % 10000;
        while (heap_len > 1) {
            heap_pop();
            long long b = heap_pop();
            heap_push(split + b);
        }
        long long got = heap_pop();
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
