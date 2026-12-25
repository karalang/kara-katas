/*
 * Bench for LeetCode #3593: the star arm on
 * 3 cases of n = 100000 (the constraint
 * ceiling), random recursive trees generated
 * in the loop. For case c an LCG seeded
 * 3593 + c * 1000003 (seed = (seed *
 * 1103515245 + 12345) % 2147483648, output
 * seed / 65536) draws node 0's cost uniform
 * in 1..10^9, then for each node i >= 1 a
 * parent uniform below i and a cost uniform
 * in 1..10^9. Generation is inside the
 * timed region for every implementation.
 * The sink folds every answer as check =
 * (check * 131 + ans + 1) % 1000000007 and
 * prints "3 cases: checksum N".
 *
 * The tables are fixed-size static arrays
 * (n = 100000 is the ceiling) reused across
 * cases, where the other mirrors allocate a
 * fresh list per case, so its time is not
 * like-for-like on allocation.
 */

#include <stdio.h>

typedef long long i64;

#define N 100000

static i64 edge_u[N], edge_v[N], cost[N];
static i64 parent_[N], order_[N], down_[N];
static i64 head_[N], adj_to[2 * N], adj_next[2 * N];

static i64 min_increase(i64 n) {
    if (n <= 1) return 0;
    for (i64 i = 0; i < n; i++) head_[i] = -1;
    i64 slots = 0;
    for (i64 i = 0; i < n - 1; i++) {
        i64 u = edge_u[i], v = edge_v[i];
        adj_to[slots] = v;
        adj_next[slots] = head_[u];
        head_[u] = slots++;
        adj_to[slots] = u;
        adj_next[slots] = head_[v];
        head_[v] = slots++;
    }
    for (i64 i = 0; i < n; i++) parent_[i] = -1;
    i64 len = 0;
    order_[len++] = 0;
    for (i64 idx = 0; idx < len; idx++) {
        i64 u = order_[idx];
        for (i64 s = head_[u]; s != -1;
             s = adj_next[s]) {
            i64 v = adj_to[s];
            if (v != parent_[u]) {
                parent_[v] = u;
                order_[len++] = v;
            }
        }
    }
    i64 ans = 0;
    for (i64 pos = len - 1; pos >= 0; pos--) {
        i64 u = order_[pos];
        i64 best = 0;
        for (i64 s = head_[u]; s != -1;
             s = adj_next[s]) {
            i64 v = adj_to[s];
            if (parent_[v] == u && down_[v] > best)
                best = down_[v];
        }
        for (i64 s = head_[u]; s != -1;
             s = adj_next[s]) {
            i64 v = adj_to[s];
            if (parent_[v] == u && down_[v] < best)
                ans += 1;
        }
        down_[u] = cost[u] + best;
    }
    return ans;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    return *seed / 65536;
}

int main(void) {
    i64 check = 0;
    for (i64 c = 0; c < 3; c++) {
        i64 seed = 3593 + c * 1000003;
        cost[0] = 1 + next_random(&seed)
            % 1000000000;
        for (i64 i = 1; i < N; i++) {
            edge_u[i - 1] = next_random(&seed) % i;
            edge_v[i - 1] = i;
            cost[i] = 1 + next_random(&seed)
                % 1000000000;
        }
        i64 ans = min_increase(N);
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    printf("3 cases: checksum %lld\n", check);
    return 0;
}
