/*
 * Bench for LeetCode #3672: the star arm on
 * 3 cases generated in the loop. Each case is
 * 100000 elements -- the length ceiling -- drawn
 * from the LCG seeded 3672, state = (state *
 * 1103515245 + 12345) % 2147483648, each element
 * state % 100000 + 1 after one LCG step, so
 * values span the whole 1..100000 range,
 * continuing across cases, with k = 5000. Each
 * case runs the full star arm: a count array
 * indexed by value and a lazy-deletion heap of
 * (-frequency, value) pairs. Generation is
 * inside the timed region for every
 * implementation. The sink folds every answer as
 * check = (check * 131 + ans) % 1000000007 and
 * prints "3 cases: checksum N".
 * The C mirror keeps the lazy heap as a flat
 * binary heap of (negated frequency, value)
 * pairs in static arrays, where the other
 * mirrors use their standard heap; the count
 * array, the pushes and the lazy deletion are
 * the same.
 *
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define MOD 1000000007LL
#define MAXN 100000
#define MAXV 100000
/* At most two pushes per index. */
#define MAXHEAP (2 * MAXN + 5)

static i64 nums[MAXN];
static i64 cnt[MAXV + 1];
static i64 heap_freq[MAXHEAP];
static i64 heap_val[MAXHEAP];
static i64 heap_len;

static int heap_less(i64 a, i64 b) {
    if (heap_freq[a] != heap_freq[b]) {
        return heap_freq[a] < heap_freq[b];
    }
    return heap_val[a] < heap_val[b];
}

static void heap_swap(i64 a, i64 b) {
    i64 f = heap_freq[a];
    i64 v = heap_val[a];
    heap_freq[a] = heap_freq[b];
    heap_val[a] = heap_val[b];
    heap_freq[b] = f;
    heap_val[b] = v;
}

static void heap_push(i64 freq, i64 val) {
    i64 i = heap_len++;
    heap_freq[i] = freq;
    heap_val[i] = val;
    while (i > 0) {
        i64 parent = (i - 1) / 2;
        if (!heap_less(i, parent)) break;
        heap_swap(i, parent);
        i = parent;
    }
}

static void heap_pop(void) {
    heap_len--;
    if (heap_len == 0) return;
    heap_freq[0] = heap_freq[heap_len];
    heap_val[0] = heap_val[heap_len];
    i64 i = 0;
    for (;;) {
        i64 left = 2 * i + 1;
        i64 right = left + 1;
        i64 smallest = i;
        if (left < heap_len
                && heap_less(left, smallest)) {
            smallest = left;
        }
        if (right < heap_len
                && heap_less(right, smallest)) {
            smallest = right;
        }
        if (smallest == i) break;
        heap_swap(i, smallest);
        i = smallest;
    }
}

static i64 mode_weight(i64 n, i64 k) {
    if (k <= 0 || k > n) return 0;
    i64 m = 0;
    for (i64 i = 0; i < n; i++) {
        if (nums[i] > m) m = nums[i];
    }
    memset(cnt, 0, sizeof(i64) * (m + 1));
    heap_len = 0;
    i64 ans = 0;
    for (i64 i = 0; i < n; i++) {
        i64 x = nums[i];
        cnt[x]++;
        heap_push(-cnt[x], x);
        if (i >= k) {
            i64 y = nums[i - k];
            cnt[y]--;
            heap_push(-cnt[y], y);
        }
        if (i >= k - 1) {
            while (-heap_freq[0]
                    != cnt[heap_val[0]]) {
                heap_pop();
            }
            ans += -heap_freq[0] * heap_val[0];
        }
    }
    return ans;
}

int main(void) {
    i64 state = 3672;
    i64 check = 0;
    for (i64 c = 0; c < 3; c++) {
        for (i64 i = 0; i < MAXN; i++) {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums[i] = state % 100000 + 1;
        }
        i64 ans = mode_weight(MAXN, 5000);
        check = (check * 131 + ans) % MOD;
    }
    printf("3 cases: checksum %lld\n", check);
    return 0;
}
