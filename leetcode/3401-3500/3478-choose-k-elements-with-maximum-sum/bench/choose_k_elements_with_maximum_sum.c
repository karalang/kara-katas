// LeetCode #3478 bench -- C: the star arm (sort
// by nums1, sweep with a min-heap of the k largest
// swept nums2 and a running sum, equal nums1
// answered as a group before pushing) on 20 random
// cases of n = 100000, k = 1000, nums1 and nums2
// values in 1..1000000 from the LCG (per element
// nums1 drawn, then nums2).
// The heap is a hand-rolled array min-heap. The checksum folds
// in every answer element in order, each as check =
// (check * 131 + ans + 1) % 1000000007.
#include <stdio.h>
#include <stdlib.h>

#define N 100000
#define K 1000

typedef struct {
    long long nums1;
    long long nums2;
    int index;
} Pair;

static int cmp_pair(const void *a, const void *b) {
    const Pair *pa = a;
    const Pair *pb = b;
    if (pa->nums1 != pb->nums1) return pa->nums1 < pb->nums1 ? -1 : 1;
    if (pa->nums2 != pb->nums2) return pa->nums2 < pb->nums2 ? -1 : 1;
    return pa->index - pb->index;
}

static void heap_push(long long *heap, int *size, long long v) {
    int i = (*size)++;
    heap[i] = v;
    while (i > 0) {
        int parent = (i - 1) / 2;
        if (heap[parent] <= heap[i]) break;
        long long tmp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = tmp;
        i = parent;
    }
}

static long long heap_pop(long long *heap, int *size) {
    long long top = heap[0];
    heap[0] = heap[--(*size)];
    int i = 0;
    for (;;) {
        int left = 2 * i + 1;
        int right = left + 1;
        int smallest = i;
        if (left < *size && heap[left] < heap[smallest]) smallest = left;
        if (right < *size && heap[right] < heap[smallest]) smallest = right;
        if (smallest == i) break;
        long long tmp = heap[smallest];
        heap[smallest] = heap[i];
        heap[i] = tmp;
        i = smallest;
    }
    return top;
}

static void find_max_sum(const long long *nums1, const long long *nums2,
                         long long *ans) {
    static Pair pairs[N];
    static long long heap[K + 1];
    for (int i = 0; i < N; i++) {
        pairs[i].nums1 = nums1[i];
        pairs[i].nums2 = nums2[i];
        pairs[i].index = i;
    }
    qsort(pairs, N, sizeof(Pair), cmp_pair);
    int size = 0;
    long long heap_sum = 0;
    int i = 0;
    while (i < N) {
        int j = i;
        while (j < N && pairs[j].nums1 == pairs[i].nums1) {
            ans[pairs[j].index] = heap_sum;
            j++;
        }
        for (int t = i; t < j; t++) {
            heap_push(heap, &size, pairs[t].nums2);
            heap_sum += pairs[t].nums2;
            if (size > K) heap_sum -= heap_pop(heap, &size);
        }
        i = j;
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long nums1[N];
    static long long nums2[N];
    static long long ans[N];
    long long seed = 3478;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < N; i++) {
            nums1[i] = 1 + next_random(&seed) % 1000000;
            nums2[i] = 1 + next_random(&seed) % 1000000;
        }
        find_max_sum(nums1, nums2, ans);
        for (int i = 0; i < N; i++)
            check = (check * 131 + ans[i] + 1) % 1000000007;
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
