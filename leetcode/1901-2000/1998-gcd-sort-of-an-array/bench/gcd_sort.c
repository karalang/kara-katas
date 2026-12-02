// LeetCode #1998: GCD Sort of an Array -- bench, the ★ arm in C
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 30000

static long long find(long long *parent, long long x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

static int cmp(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x > y) - (x < y);
}

static int gcd_sort(const long long *nums, int n) {
    long long most = nums[0];
    for (int i = 1; i < n; i++) if (nums[i] > most) most = nums[i];
    long long *smallest = malloc(sizeof(long long) * (most + 1));
    for (long long i = 0; i <= most; i++) smallest[i] = i;
    for (long long p = 2; p * p <= most; p++) {
        if (smallest[p] == p) {
            for (long long m = p * p; m <= most; m += p) {
                if (smallest[m] == m) smallest[m] = p;
            }
        }
    }
    long long *parent = malloc(sizeof(long long) * (most + 1));
    for (long long i = 0; i <= most; i++) parent[i] = i;
    for (int i = 0; i < n; i++) {
        long long v = nums[i], x = v;
        while (x > 1) {
            long long q = smallest[x];
            long long a = find(parent, v), b = find(parent, q);
            parent[a] = b;
            while (x % q == 0) x /= q;
        }
    }
    long long *sorted = malloc(sizeof(long long) * n);
    memcpy(sorted, nums, sizeof(long long) * n);
    qsort(sorted, n, sizeof(long long), cmp);
    int ok = 1;
    for (int i = 0; i < n; i++) {
        if (find(parent, nums[i]) != find(parent, sorted[i])) {
            ok = 0;
            break;
        }
    }
    free(smallest);
    free(parent);
    free(sorted);
    return ok;
}

static long long seed = 1998;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static long long lists[10][N];

int main(void) {
    for (int k = 0; k < 10; k++)
        for (int i = 0; i < N; i++) {
            long long v = 2 + next_random() % 99999;
            lists[k][i] = k % 2 == 0 ? v - v % 2 : v;
        }
    long long check = 0;
    for (int r = 0; r < 100; r++) {
        check = (check * 3 + (gcd_sort(lists[check % 10], N) ? 2 : 1)) % 1000000007;
    }
    printf("100 calls: checksum %lld\n", check);
    return 0;
}
