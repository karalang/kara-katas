// LeetCode #3477 bench -- C: the star arm (a segment
// tree of basket capacities; each fruit descends to the
// leftmost leaf whose capacity fits it, or is unplaced
// when the root maximum is too small) on 50 random
// cases of n = 20000 from the LCG, fruits then baskets,
// values in 1..1000, scaled far beyond the n <= 100
// constraint so the work is measurable. The checksum
// folds in each unplaced count.
#include <stdio.h>

#define N 20000
#define SIZE 32768

static long long num_of_unplaced_fruits(const long long *fruits,
                                        const long long *baskets) {
    static long long tree[2 * SIZE];
    for (int i = 0; i < 2 * SIZE; i++) tree[i] = 0;
    for (int i = 0; i < N; i++) tree[SIZE + i] = baskets[i];
    for (int node = SIZE - 1; node >= 1; node--) {
        long long left = tree[2 * node];
        long long right = tree[2 * node + 1];
        tree[node] = left > right ? left : right;
    }
    long long unplaced = 0;
    for (int i = 0; i < N; i++) {
        long long fruit = fruits[i];
        if (tree[1] < fruit) {
            unplaced++;
            continue;
        }
        int node = 1;
        while (node < SIZE) {
            node *= 2;
            if (tree[node] < fruit) node++;
        }
        tree[node] = 0;
        for (node /= 2; node >= 1; node /= 2) {
            long long left = tree[2 * node];
            long long right = tree[2 * node + 1];
            tree[node] = left > right ? left : right;
        }
    }
    return unplaced;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    static long long fruits[N];
    static long long baskets[N];
    long long seed = 3477;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++)
            fruits[i] = 1 + next_random(&seed) % 1000;
        for (int i = 0; i < N; i++)
            baskets[i] = 1 + next_random(&seed) % 1000;
        check = (check * 131 + num_of_unplaced_fruits(fruits, baskets)) % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
