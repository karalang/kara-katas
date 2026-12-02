// Mirror of subsequence.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define N 50000

static int64_t seed = 3165;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t value(void) {
    int64_t hi = next_random();
    int64_t lo = next_random();
    int64_t v = (hi * 32768 + lo) % 100001;
    return next_random() % 2 == 0 ? v : -v;
}

// best[2 * first + last]: `first` / `last` 1 when that end may be taken
typedef struct {
    int64_t best[4];
} Node;

static Node leaf(int64_t v) {
    Node node = {{0, 0, 0, v > 0 ? v : 0}};
    return node;
}

static Node join(const Node *left, const Node *right) {
    Node node;
    for (int first = 0; first < 2; first++) {
        for (int last = 0; last < 2; last++) {
            int64_t through_left = left->best[2 * first + 1] + right->best[last];
            int64_t through_right = left->best[2 * first] + right->best[2 + last];
            node.best[2 * first + last] = through_left > through_right ? through_left : through_right;
        }
    }
    return node;
}

static void build(Node *tree, const int64_t *nums, int64_t at, int64_t lo, int64_t hi) {
    if (lo == hi) {
        tree[at] = leaf(nums[lo]);
        return;
    }
    int64_t mid = (lo + hi) / 2;
    build(tree, nums, 2 * at, lo, mid);
    build(tree, nums, 2 * at + 1, mid + 1, hi);
    tree[at] = join(&tree[2 * at], &tree[2 * at + 1]);
}

static void update(Node *tree, int64_t at, int64_t lo, int64_t hi, int64_t pos, int64_t v) {
    if (lo == hi) {
        tree[at] = leaf(v);
        return;
    }
    int64_t mid = (lo + hi) / 2;
    if (pos <= mid) {
        update(tree, 2 * at, lo, mid, pos, v);
    } else {
        update(tree, 2 * at + 1, mid + 1, hi, pos, v);
    }
    tree[at] = join(&tree[2 * at], &tree[2 * at + 1]);
}

static int64_t maximum_sum_subsequence(const int64_t *nums, int64_t n, const int64_t *pos,
                                       const int64_t *xs, int64_t q) {
    Node *tree = malloc(4 * n * sizeof(Node));
    for (int64_t i = 0; i < 4 * n; i++) tree[i] = leaf(0);
    build(tree, nums, 1, 0, n - 1);
    int64_t sum = 0;
    for (int64_t i = 0; i < q; i++) {
        update(tree, 1, 0, n - 1, pos[i], xs[i]);
        sum = (sum + tree[1].best[3]) % MOD;
    }
    free(tree);
    return sum;
}

int main(void) {
    static int64_t nums[3][N], pos[3][N], xs[3][N];
    for (int c = 0; c < 3; c++) {
        for (int i = 0; i < N; i++) nums[c][i] = value();
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            int64_t lo = next_random();
            pos[c][i] = (hi * 32768 + lo) % N;
            xs[c][i] = value();
        }
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < 3; c++) {
        int64_t sum = maximum_sum_subsequence(nums[c], N, pos[c], xs[c], N);
        total += sum;
        check = (check * 31 + sum) % MOD;
    }
    printf("3 cases of 50000 values and 50000 queries: sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}
