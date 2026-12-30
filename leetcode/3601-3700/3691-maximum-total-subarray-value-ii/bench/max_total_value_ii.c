/*
 * Bench for LeetCode #3691: the star arm on
 * 20 cases generated in the loop. The LCG
 * seeded 3691 -- state = (state * 1103515245 +
 * 12345) % 2147483648 -- continues across
 * cases, and each case is 2500 elements, each
 * element state % 1000000000 after one LCG
 * step, so values span 0..999999999, with
 * k = 8000 subarrays asked for. Each case
 * builds the sparse tables (static arrays,
 * n fixed at 2500) and merges the per-left-end
 * value lists through a binary heap; the
 * answer x folds into the sink as check =
 * (check * 131 + x) % 1000000007. Generation
 * is inside the timed region for every
 * implementation. Prints "20 cases: checksum
 * N".
 *
 */

#include <stdio.h>

typedef long long i64;

#define N 2500
#define LEVELS 12

static i64 st_max[LEVELS][N];
static i64 st_min[LEVELS][N];
static i64 logs_[N + 1];

typedef struct {
    i64 value;
    i64 l;
    i64 r;
} Entry;

static Entry heap[N];
static i64 heap_len;

static int entry_less(Entry a, Entry b) {
    if (a.value != b.value)
        return a.value < b.value;
    if (a.l != b.l)
        return a.l < b.l;
    return a.r < b.r;
}

static void heap_push(Entry e) {
    i64 i = heap_len++;
    heap[i] = e;
    while (i > 0) {
        i64 parent = (i - 1) / 2;
        if (!entry_less(heap[parent], heap[i]))
            break;
        Entry tmp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = tmp;
        i = parent;
    }
}

static Entry heap_pop(void) {
    Entry top = heap[0];
    heap[0] = heap[--heap_len];
    i64 i = 0;
    for (;;) {
        i64 left = 2 * i + 1;
        i64 right = 2 * i + 2;
        i64 best = i;
        if (left < heap_len
                && entry_less(heap[best],
                    heap[left]))
            best = left;
        if (right < heap_len
                && entry_less(heap[best],
                    heap[right]))
            best = right;
        if (best == i)
            break;
        Entry tmp = heap[best];
        heap[best] = heap[i];
        heap[i] = tmp;
        i = best;
    }
    return top;
}

static i64 range_value(i64 l, i64 r) {
    i64 j = logs_[r - l + 1];
    i64 span = 1LL << j;
    i64 hi = st_max[j][l] > st_max[j][r - span + 1]
        ? st_max[j][l] : st_max[j][r - span + 1];
    i64 lo = st_min[j][l] < st_min[j][r - span + 1]
        ? st_min[j][l] : st_min[j][r - span + 1];
    return hi - lo;
}

static i64 max_total_value_ii(i64 *nums, i64 k) {
    i64 n = N;
    i64 total = n * (n + 1) / 2;
    i64 take = k < total ? k : total;
    logs_[0] = 0;
    logs_[1] = 0;
    for (i64 i = 2; i <= n; i++)
        logs_[i] = logs_[i / 2] + 1;
    for (i64 i = 0; i < n; i++) {
        st_max[0][i] = nums[i];
        st_min[0][i] = nums[i];
    }
    for (i64 level = 1; (1LL << level) <= n;
            level++) {
        i64 step = 1LL << (level - 1);
        i64 count = n - (1LL << level) + 1;
        for (i64 i = 0; i < count; i++) {
            i64 a = st_max[level - 1][i];
            i64 b = st_max[level - 1][i + step];
            st_max[level][i] = a > b ? a : b;
            a = st_min[level - 1][i];
            b = st_min[level - 1][i + step];
            st_min[level][i] = a < b ? a : b;
        }
    }
    heap_len = 0;
    for (i64 l = 0; l < n; l++) {
        Entry e = {range_value(l, n - 1), l, n - 1};
        heap_push(e);
    }
    i64 ans = 0;
    for (i64 i = 0; i < take; i++) {
        Entry top = heap_pop();
        ans += top.value;
        if (top.r > top.l) {
            Entry e = {range_value(top.l,
                top.r - 1), top.l, top.r - 1};
            heap_push(e);
        }
    }
    return ans;
}

int main(void) {
    i64 state = 3691;
    i64 check = 0;
    for (i64 c = 0; c < 20; c++) {
        i64 nums[N];
        for (i64 i = 0; i < N; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 1000000000;
        }
        i64 ans = max_total_value_ii(nums, 8000);
        check = (check * 131 + ans)
            % 1000000007;
    }
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
