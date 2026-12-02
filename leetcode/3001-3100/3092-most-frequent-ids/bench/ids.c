// LeetCode #3092 bench -- the ★ arm's mirror: every new (count, id) on a
// largest-first binary heap, stale tops popped. C has no hash map; the
// ids are small integers, so the counts live in an array indexed by id.
#include <stdio.h>
#include <stdlib.h>

typedef struct { long long count, id; } Entry;

static int above(Entry a, Entry b) { return a.count > b.count || (a.count == b.count && a.id > b.id); }

static void push(Entry *h, long *size, Entry e) {
    long i = (*size)++;
    h[i] = e;
    while (i > 0) {
        long p = (i - 1) / 2;
        if (!above(h[i], h[p])) break;
        Entry t = h[i]; h[i] = h[p]; h[p] = t;
        i = p;
    }
}

static void pop(Entry *h, long *size) {
    h[0] = h[--(*size)];
    long i = 0;
    for (;;) {
        long l = 2 * i + 1, r = l + 1, best = i;
        if (l < *size && above(h[l], h[best])) best = l;
        if (r < *size && above(h[r], h[best])) best = r;
        if (best == i) break;
        Entry t = h[i]; h[i] = h[best]; h[best] = t;
        i = best;
    }
}

static void most_frequent_i_ds(const long long *nums, const long long *freq, long n, long long top_id, long long *ans) {
    long long *counts = calloc(top_id + 1, sizeof(long long));
    Entry *heap = malloc(sizeof(Entry) * n);
    long size = 0;
    for (long i = 0; i < n; i++) {
        long long id = nums[i];
        counts[id] += freq[i];
        push(heap, &size, (Entry){counts[id], id});
        while (size > 0 && counts[heap[0].id] != heap[0].count) pop(heap, &size);
        ans[i] = size > 0 ? heap[0].count : 0;
    }
    free(counts);
    free(heap);
}

static long long seed = 3092;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static void steps(long n, long long ids, long long most, long long *nums, long long *freq) {
    long long *held = calloc(ids + 1, sizeof(long long));
    for (long i = 0; i < n; i++) {
        long long id = 1 + next_random() % ids;
        long long f;
        if (held[id] > 0 && next_random() % 2 == 0) f = -(1 + next_random() % held[id]);
        else f = 1 + next_random() % most;
        held[id] += f;
        nums[i] = id;
        freq[i] = f;
    }
    free(held);
}

int main(void) {
    const int runs = 10;
    const long n = 200000;
    const long long ids = 50000;
    long long **nums = malloc(sizeof(long long *) * runs), **freq = malloc(sizeof(long long *) * runs);
    for (int r = 0; r < runs; r++) {
        nums[r] = malloc(sizeof(long long) * n);
        freq[r] = malloc(sizeof(long long) * n);
        steps(n, ids, 100000, nums[r], freq[r]);
    }
    long long *ans = malloc(sizeof(long long) * n);
    long long check = 0;
    for (int r = 0; r < runs; r++) {
        most_frequent_i_ds(nums[r], freq[r], n, ids, ans);
        for (long i = 0; i < n; i++) check = (check * 31 + ans[i]) % 1000000007;
    }
    printf("%d runs of %ld steps over %lld ids: checksum %lld\n", runs, n, ids, check);
    for (int r = 0; r < runs; r++) { free(nums[r]); free(freq[r]); }
    free(nums); free(freq); free(ans);
    return 0;
}
