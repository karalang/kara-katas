// LeetCode #3479 bench -- C: the star arm (iterative
// segment tree of basket-capacity maxima, descending to
// the leftmost fitting basket) on 10 random cases of
// n = 20000 from the LCG, fruits then baskets with values
// in 1..1000000000. The checksum folds in each answer.
#include <stdio.h>
#include <string.h>

#define N 20000
#define SIZE 32768

static long long num_of_unplaced_fruits(const long long *fruits,
                                        const long long *baskets) {
    static long long tree[2 * SIZE];
    memset(tree, 0, sizeof(tree));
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
        } else {
            int at = 1;
            while (at < SIZE) {
                at *= 2;
                if (tree[at] < fruit) at += 1;
            }
            tree[at] = 0;
            at /= 2;
            while (at >= 1) {
                long long left = tree[2 * at];
                long long right = tree[2 * at + 1];
                tree[at] = left > right ? left : right;
                if (at == 1) break;
                at /= 2;
            }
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
    long long seed = 3479;
    long long check = 0;
    for (int c = 0; c < 10; c++) {
        for (int i = 0; i < N; i++)
            fruits[i] = 1 + next_random(&seed) % 1000000000;
        for (int i = 0; i < N; i++)
            baskets[i] = 1 + next_random(&seed) % 1000000000;
        check = (check * 131 + num_of_unplaced_fruits(fruits, baskets)) % 1000000007;
    }
    printf("10 random cases: checksum %lld\n", check);
    return 0;
}
