// LeetCode #3493 bench -- C: the star arm
// (union-find over per-row value sets, each pair
// tested by iterating the smaller set and counting
// members of the larger, stopping at k) on 50
// random instances of n = 100, m = 100, values in
// 1..=100, k = 48 from the LCG (seed 3493). Rows
// hold ~64 distinct values and share ~40, so k = 48
// sits above the typical common count: most pairs
// scan the whole smaller set and only a few
// percent are edges, leaving a nontrivial component
// count per case. Generation is inside the timed
// region. The checksum folds in each answer. The
// set is a small open-addressing hash table
// (capacity 256, 0 = empty slot, values >= 1).
#include <stdio.h>
#include <string.h>

#define N 100
#define M 100
#define CAP 256

static long long properties[N][M];
static long long table[N][CAP];
static int distinct[N];
static int parent[N];

static unsigned hash_of(long long v) {
    return (unsigned)(v * 2654435761LL) >> 24;
}

static void set_insert(int i, long long v) {
    unsigned h = hash_of(v) & (CAP - 1);
    while (table[i][h] != 0 && table[i][h] != v)
        h = (h + 1) & (CAP - 1);
    if (table[i][h] == 0) {
        table[i][h] = v;
        distinct[i]++;
    }
}

static int set_contains(int i, long long v) {
    unsigned h = hash_of(v) & (CAP - 1);
    while (table[i][h] != 0) {
        if (table[i][h] == v) return 1;
        h = (h + 1) & (CAP - 1);
    }
    return 0;
}

static int find_root(int x) {
    if (parent[x] == x) return x;
    int root = find_root(parent[x]);
    parent[x] = root;
    return root;
}

static int shares_at_least(int i, int j, long long k) {
    int smaller = distinct[i] <= distinct[j] ? i : j;
    int larger = smaller == i ? j : i;
    long long count = 0;
    for (int s = 0; s < CAP; s++) {
        long long v = table[smaller][s];
        if (v != 0 && set_contains(larger, v)) {
            count++;
            if (count >= k) return 1;
        }
    }
    return 0;
}

static long long number_of_components(long long k) {
    memset(table, 0, sizeof table);
    for (int i = 0; i < N; i++) {
        distinct[i] = 0;
        parent[i] = i;
        for (int j = 0; j < M; j++)
            set_insert(i, properties[i][j]);
    }
    long long components = N;
    for (int i = 0; i < N; i++) {
        for (int j = i + 1; j < N; j++) {
            if (shares_at_least(i, j, k)) {
                int ri = find_root(i);
                int rj = find_root(j);
                if (ri != rj) {
                    parent[ri] = rj;
                    components--;
                }
            }
        }
    }
    return components;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3493;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++)
            for (int j = 0; j < M; j++)
                properties[i][j] = 1 + next_random(&seed) % 100;
        check = (check * 131 + number_of_components(48)) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
