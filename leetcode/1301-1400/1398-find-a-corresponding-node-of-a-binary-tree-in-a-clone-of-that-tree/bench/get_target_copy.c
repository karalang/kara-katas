/* LeetCode #1398 bench -- C: the star arm, parallel DFS of original
 * and clone (trees as left/right child arrays, clone ids permuted). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t solve(const int32_t *left, const int32_t *right,
                     const int32_t *cleft, const int32_t *cright,
                     int64_t croot, int64_t target, int64_t n) {
    int64_t *stack = malloc((size_t)(2 * n) * sizeof(int64_t));
    int64_t top = 0;
    stack[top++] = 0;
    stack[top++] = croot;
    int64_t answer = -1;
    while (top > 0) {
        int64_t clone = stack[--top];
        int64_t node = stack[--top];
        if (node == target) {
            answer = clone;
            break;
        }
        if (left[node] >= 0) {
            stack[top++] = left[node];
            stack[top++] = cleft[clone];
        }
        if (right[node] >= 0) {
            stack[top++] = right[node];
            stack[top++] = cright[clone];
        }
    }
    free(stack);
    return answer;
}

int main(void) {
    int64_t seed = 1398;
    int64_t check = 0;
    const int64_t n = 100000;
    for (int round = 0; round < 200; round++) {
        int32_t *left = malloc((size_t)n * sizeof(int32_t));
        int32_t *right = malloc((size_t)n * sizeof(int32_t));
        int32_t *cleft = malloc((size_t)n * sizeof(int32_t));
        int32_t *cright = malloc((size_t)n * sizeof(int32_t));
        int64_t *perm = malloc((size_t)n * sizeof(int64_t));
        for (int64_t i = 0; i < n; i++) {
            left[i] = -1;
            right[i] = -1;
            cleft[i] = -1;
            cright[i] = -1;
            perm[i] = i;
        }
        for (int64_t i = 1; i < n; i++) {
            int64_t parent = (i - 1) / 2;
            if (i % 2 == 1)
                left[parent] = (int32_t)i;
            else
                right[parent] = (int32_t)i;
        }
        for (int64_t i = n - 1; i > 0; i--) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            int64_t j = (seed / 65536) % (i + 1);
            int64_t tmp = perm[i];
            perm[i] = perm[j];
            perm[j] = tmp;
        }
        for (int64_t node = 0; node < n; node++) {
            if (left[node] >= 0)
                cleft[perm[node]] = (int32_t)perm[left[node]];
            if (right[node] >= 0)
                cright[perm[node]] = (int32_t)perm[right[node]];
        }
        check = (check * 131 +
                 solve(left, right, cleft, cright, perm[0], n - 1, n)) %
                1000000007;
        free(left);
        free(right);
        free(cleft);
        free(cright);
        free(perm);
    }
    printf("1398 bench checksum %lld\n", (long long)check);
    return 0;
}
