// LeetCode #3073 -- the bench twin of triplet.kara in C: the values
// before in a treap written out, as C has no ordered set.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { int64_t key; uint32_t prio; int32_t left, right; } Node;

static Node *pool;
static int32_t used;
static uint32_t rng;

static uint32_t xorshift(void) {
    rng ^= rng << 13; rng ^= rng >> 17; rng ^= rng << 5;
    return rng;
}

static int32_t rotate_right(int32_t t) {
    int32_t l = pool[t].left;
    pool[t].left = pool[l].right; pool[l].right = t;
    return l;
}

static int32_t rotate_left(int32_t t) {
    int32_t r = pool[t].right;
    pool[t].right = pool[r].left; pool[r].left = t;
    return r;
}

static int32_t insert(int32_t t, int64_t key) {
    if (t < 0) {
        pool[used] = (Node){ key, xorshift(), -1, -1 };
        return used++;
    }
    if (key < pool[t].key) {
        pool[t].left = insert(pool[t].left, key);
        if (pool[pool[t].left].prio > pool[t].prio) t = rotate_right(t);
    } else if (key > pool[t].key) {
        pool[t].right = insert(pool[t].right, key);
        if (pool[pool[t].right].prio > pool[t].prio) t = rotate_left(t);
    }
    return t;
}

// the largest key < key: found is set to 0 when there is none
static int64_t lower_of(int32_t t, int64_t key, int *found) {
    int64_t best = 0;
    *found = 0;
    while (t >= 0) {
        if (pool[t].key < key) { best = pool[t].key; *found = 1; t = pool[t].right; }
        else t = pool[t].left;
    }
    return best;
}

static int64_t maximum_triplet_value(const int64_t *nums, int64_t n, int64_t *largest_after) {
    largest_after[n - 1] = INT64_MIN;
    for (int64_t j = n - 2; j >= 0; j--) {
        largest_after[j] = largest_after[j + 1] > nums[j + 1] ? largest_after[j + 1] : nums[j + 1];
    }
    used = 0;
    rng = 2463534242u;
    int32_t root = insert(-1, nums[0]);
    int64_t best = INT64_MIN;
    for (int64_t j = 1; j < n - 1; j++) {
        int64_t v = nums[j];
        if (largest_after[j] > v) {
            int found;
            int64_t first = lower_of(root, v, &found);
            if (found && first - v + largest_after[j] > best) {
                best = first - v + largest_after[j];
            }
        }
        root = insert(root, v);
    }
    return best;
}

static int64_t seed = 3073;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 100, size = 10000, rounds = 2;
    int64_t *cases = malloc(sizeof *cases * count * size);
    for (int64_t i = 0; i < count * size; i++) {
        int64_t hi = next_random();
        cases[i] = 1 + (hi * 32768 + next_random()) % 1000000000;
    }
    pool = malloc(sizeof *pool * size);
    int64_t *largest_after = malloc(sizeof *largest_after * size);
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            check = (check * 31 + maximum_triplet_value(cases + c * size, size, largest_after) % 1000000007 + round) % 1000000007;
        }
    }
    printf("%lld arrays of %lld values, %lld rounds: checksum %lld\n", (long long)count, (long long)size, (long long)rounds, (long long)check);
    free(cases);
    free(pool);
    free(largest_after);
    return 0;
}
