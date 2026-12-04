// LeetCode #3327 -- the bench in C, the ★ arm: one walk from the root
// writes the post-order string, each node's string the stretch its
// subtree wrote; Manacher's algorithm over the string with `#` between
// letters says whether each stretch is a palindrome. 18 trees of 100000
// nodes. Children are kept as arrays from a count per node, filled in
// increasing order.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t *child_start, *child_list, *start, *finish;
static char *order;
static int64_t order_len;

static void walk(int64_t x, const char *s) {
    start[x] = order_len;
    for (int64_t k = child_start[x]; k < child_start[x + 1]; k++) walk(child_list[k], s);
    order[order_len++] = s[x];
    finish[x] = order_len - 1;
}

static void find_answer(const int64_t *parent, const char *s, int64_t n, char *answer) {
    child_start = calloc(n + 1, sizeof(int64_t));
    child_list = malloc(n * sizeof(int64_t));
    start = malloc(n * sizeof(int64_t));
    finish = malloc(n * sizeof(int64_t));
    order = malloc(n);
    order_len = 0;
    for (int64_t i = 1; i < n; i++) child_start[parent[i] + 1]++;
    for (int64_t i = 0; i < n; i++) child_start[i + 1] += child_start[i];
    int64_t *fill = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) fill[i] = child_start[i];
    for (int64_t i = 1; i < n; i++) child_list[fill[parent[i]]++] = i;
    free(fill);
    walk(0, s);
    int64_t m = 2 * n + 1;
    char *t = malloc(m);
    t[0] = '#';
    for (int64_t i = 0; i < n; i++) {
        t[2 * i + 1] = order[i];
        t[2 * i + 2] = '#';
    }
    int64_t *radius = malloc(m * sizeof(int64_t));
    int64_t centre = 0, right = 0;
    for (int64_t i = 0; i < m; i++) {
        int64_t r = 0;
        if (i < right) {
            r = radius[2 * centre - i];
            if (right - i < r) r = right - i;
        }
        while (i - r - 1 >= 0 && i + r + 1 < m && t[i - r - 1] == t[i + r + 1]) r++;
        radius[i] = r;
        if (i + r > right) {
            centre = i;
            right = i + r;
        }
    }
    for (int64_t x = 0; x < n; x++)
        answer[x] = radius[start[x] + finish[x] + 1] >= finish[x] - start[x] + 1;
    free(t);
    free(radius);
    free(child_start);
    free(child_list);
    free(start);
    free(finish);
    free(order);
}

static int64_t seed = 3327;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 18 trees of 100000 nodes, the constraints' most, all drawn before
    // any is answered: by turns each node's parent drawn from all the
    // nodes before it, or from the three just before it, so the tree is
    // deep; letters from the first 1 to 3
    enum { TREES = 18, N = 100000 };
    static int64_t parents[TREES][N];
    static char letters[TREES][N + 1];
    static char answer[N];
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    for (int t = 0; t < TREES; t++) {
        for (int64_t i = 0; i < N; i++) {
            if (i == 0) parents[t][i] = -1;
            else if (t % 2 == 0) parents[t][i] = next_random() % i;
            else {
                int64_t p = i - 1 - next_random() % 3;
                parents[t][i] = p < 0 ? 0 : p;
            }
        }
        int64_t top = 1 + next_random() % 3;
        for (int64_t i = 0; i < N; i++) letters[t][i] = alphabet[next_random() % top];
        letters[t][N] = 0;
    }
    int64_t yes = 0, check = 0;
    for (int t = 0; t < TREES; t++) {
        find_answer(parents[t], letters[t], N, answer);
        for (int64_t x = 0; x < N; x++) {
            int64_t bit = answer[x];
            yes += bit;
            check = (check * 3 + bit + 1) % 1000000007;
        }
    }
    printf("%d trees of 100000 nodes: %lld palindromes, checksum %lld\n", TREES, (long long)yes,
           (long long)check);
    return 0;
}
