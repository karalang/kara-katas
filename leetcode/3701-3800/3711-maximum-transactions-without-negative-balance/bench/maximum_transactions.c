/* Bench for LeetCode #3711: the star arm
 * on 200 cases generated in the loop, each
 * 5000 transactions uniform in -1000..1000
 * from the LCG seeded 3711 (state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. Each case runs
 * the regret greedy with a min-heap of
 * taken transactions; generation is inside
 * the timed region for every
 * implementation. The sink folds each
 * answer with fold(check, ans) =
 * (check * 131 + ans) % 1000000007 and
 * prints "200 cases: checksum N". */

#include <stdio.h>

#define N 5000

static long long heap[N];
static int heap_len;

static void heap_push(long long x) {
    int i = heap_len++;
    heap[i] = x;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (heap[p] <= heap[i]) break;
        long long t = heap[p];
        heap[p] = heap[i];
        heap[i] = t;
        i = p;
    }
}

static long long heap_pop(void) {
    long long top = heap[0];
    heap[0] = heap[--heap_len];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, m = i;
        if (l < heap_len && heap[l] < heap[m])
            m = l;
        if (r < heap_len && heap[r] < heap[m])
            m = r;
        if (m == i) break;
        long long t = heap[m];
        heap[m] = heap[i];
        heap[i] = t;
        i = m;
    }
    return top;
}

static long long max_transactions(
        long long *transactions) {
    long long balance = 0;
    long long count = 0;
    heap_len = 0;
    for (int i = 0; i < N; i++) {
        balance += transactions[i];
        heap_push(transactions[i]);
        count += 1;
        if (balance < 0) {
            balance -= heap_pop();
            count -= 1;
        }
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3711;
    long long check = 0;
    static long long transactions[N];
    for (int c = 0; c < 200; c++) {
        for (int t = 0; t < N; t++)
            transactions[t] =
                next_random(&seed) % 2001 - 1000;
        check = (check * 131
            + max_transactions(transactions))
            % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n", check);
    return 0;
}
