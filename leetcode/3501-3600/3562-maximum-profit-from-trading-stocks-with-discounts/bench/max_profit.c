// LeetCode #3562 bench -- C: the
// star arm (recursive tree DP with
// knapsack profile merging: each
// employee returns full-price and
// discounted budget profiles, children
// merged from the matching row) on 48
// cases at n = 160, budget = 80,
// generated in the loop from the LCG
// (seed 3562): each employee i >= 2
// draws a boss in 1..i (a random
// recursive tree), then present and
// future are drawn in 1..=50.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got % 1000000007 + 1) % 1000000007.

#include <stdio.h>
#include <stdlib.h>

static long long present_[160];
static long long future_[160];
static long long children_[160][160];
static long long child_count_[160];
static long long budget_ = 80;

static long long *merge_profiles(
        const long long *a,
        const long long *b) {
    long long *merged = malloc(
        (budget_ + 1) * sizeof(long long));
    for (long long total = 0;
            total <= budget_; total++) {
        long long best = a[total] + b[0];
        for (long long split = 1;
                split <= total; split++) {
            long long cand =
                a[total - split] + b[split];
            if (cand > best) best = cand;
        }
        merged[total] = best;
    }
    return merged;
}

static void subtree_profiles(long long u,
        long long **full_out,
        long long **discounted_out) {
    long long *skip = calloc(budget_ + 1,
        sizeof(long long));
    long long *buy_children = calloc(
        budget_ + 1, sizeof(long long));
    for (long long ci = 0;
            ci < child_count_[u]; ci++) {
        long long v = children_[u][ci];
        long long *child_full;
        long long *child_discounted;
        subtree_profiles(v, &child_full,
            &child_discounted);
        long long *next_skip =
            merge_profiles(skip, child_full);
        long long *next_buy = merge_profiles(
            buy_children, child_discounted);
        free(skip);
        free(buy_children);
        free(child_full);
        free(child_discounted);
        skip = next_skip;
        buy_children = next_buy;
    }
    long long *full = malloc(
        (budget_ + 1) * sizeof(long long));
    long long *discounted = malloc(
        (budget_ + 1) * sizeof(long long));
    long long half = present_[u] / 2;
    for (long long b = 0; b <= budget_;
            b++) {
        full[b] = skip[b];
        if (b >= present_[u]) {
            long long cand =
                buy_children[b - present_[u]]
                + future_[u] - present_[u];
            if (cand > full[b]) full[b] = cand;
        }
        discounted[b] = skip[b];
        if (b >= half) {
            long long cand =
                buy_children[b - half]
                + future_[u] - half;
            if (cand > discounted[b]) {
                discounted[b] = cand;
            }
        }
    }
    free(skip);
    free(buy_children);
    *full_out = full;
    *discounted_out = discounted;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3562;
    long long check = 0;
    for (long long c = 0; c < 48; c++) {
        long long n = 160;
        for (long long i = 0; i < n; i++) {
            child_count_[i] = 0;
        }
        for (long long i = 2; i <= n; i++) {
            long long boss = 1
                + next_random(&seed) % (i - 1);
            children_[boss - 1]
                [child_count_[boss - 1]++] =
                i - 1;
        }
        for (long long i = 0; i < n; i++) {
            present_[i] =
                1 + next_random(&seed) % 50;
        }
        for (long long i = 0; i < n; i++) {
            future_[i] =
                1 + next_random(&seed) % 50;
        }
        long long *root;
        long long *discounted;
        subtree_profiles(0, &root,
            &discounted);
        long long got = root[budget_];
        free(root);
        free(discounted);
        check = (check * 131
            + got % 1000000007LL + 1)
            % 1000000007LL;
    }
    printf("48 cases: checksum %lld\n",
           check);
    return 0;
}
