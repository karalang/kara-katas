// LeetCode #3510 bench -- C: the star arm (a
// hand-rolled binary min-heap of (sum, left
// index) pairs over prev/next/alive
// linked-list arrays, a descent count, and
// lazy stale-entry validation) on 5 random
// cases of 100000 values in
// -1000000000..=1000000000 from the LCG
// (seed 3510; each value combining two LCG
// outputs). Random signed values merge
// almost all the way down to one element, so
// each case does about 100000 merges.
// Generation is inside the timed region. The
// checksum folds in each answer.
#include <stdio.h>

#define N 100000
#define HEAP_CAP 400000

static long long val[N];
static int prev_idx[N];
static int next_idx[N];
static int alive[N];

typedef struct {
    long long sum;
    int left;
} Pair;

static Pair heap[HEAP_CAP];
static int heap_len;

static int pair_less(Pair a, Pair b) {
    if (a.sum != b.sum)
        return a.sum < b.sum;
    return a.left < b.left;
}

static void heap_push(long long sum, int left) {
    int i = heap_len++;
    heap[i].sum = sum;
    heap[i].left = left;
    while (i > 0) {
        int parent = (i - 1) / 2;
        if (!pair_less(heap[i], heap[parent]))
            break;
        Pair tmp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = tmp;
        i = parent;
    }
}

static Pair heap_pop(void) {
    Pair top = heap[0];
    heap[0] = heap[--heap_len];
    int i = 0;
    for (;;) {
        int left = 2 * i + 1;
        int right = left + 1;
        int smallest = i;
        if (left < heap_len
            && pair_less(heap[left], heap[smallest]))
            smallest = left;
        if (right < heap_len
            && pair_less(heap[right], heap[smallest]))
            smallest = right;
        if (smallest == i)
            break;
        Pair tmp = heap[smallest];
        heap[smallest] = heap[i];
        heap[i] = tmp;
        i = smallest;
    }
    return top;
}

static long long minimum_pair_removal(void) {
    for (int i = 0; i < N; i++) {
        prev_idx[i] = i - 1;
        next_idx[i] = i + 1;
        alive[i] = 1;
    }
    next_idx[N - 1] = -1;
    heap_len = 0;
    long long descents = 0;
    for (int i = 0; i < N - 1; i++) {
        if (val[i] > val[i + 1])
            descents++;
        heap_push(val[i] + val[i + 1], i);
    }
    long long ops = 0;
    while (descents > 0) {
        Pair top = heap_pop();
        int left = top.left;
        if (!alive[left])
            continue;
        int right = next_idx[left];
        if (right < 0 || !alive[right])
            continue;
        if (top.sum != val[left] + val[right])
            continue;
        int before = prev_idx[left];
        int after = next_idx[right];
        if (before >= 0 && val[before] > val[left])
            descents--;
        if (val[left] > val[right])
            descents--;
        if (after >= 0 && val[right] > val[after])
            descents--;
        val[left] += val[right];
        alive[right] = 0;
        next_idx[left] = after;
        if (after >= 0)
            prev_idx[after] = left;
        if (before >= 0) {
            if (val[before] > val[left])
                descents++;
            heap_push(val[before] + val[left], before);
        }
        if (after >= 0) {
            if (val[left] > val[after])
                descents++;
            heap_push(val[left] + val[after], left);
        }
        ops++;
    }
    return ops;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long next_big(long long *seed) {
    return (next_random(seed) * 32768
            + next_random(seed)) % 2000000001
        - 1000000000;
}

int main(void) {
    long long seed = 3510;
    long long check = 0;
    for (int c = 0; c < 5; c++) {
        for (int i = 0; i < N; i++)
            val[i] = next_big(&seed);
        long long got = minimum_pair_removal();
        check = (check * 131 + got % 1000000007)
            % 1000000007;
    }
    printf("5 random cases: checksum %lld\n", check);
    return 0;
}
