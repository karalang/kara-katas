// LeetCode #1469 bench -- C: the star arm (DFS), same workload.
#include <stdio.h>
#include <stdlib.h>
static int cmp_long(const void *a, const void *b) {
    long x = *(const long *)a, y = *(const long *)b;
    return (x > y) - (x < y);
}
int main(void) {
    const long n = 100000;
    long *left = malloc(n * sizeof(long)), *right = malloc(n * sizeof(long));
    long *val = malloc(n * sizeof(long)), *stack = malloc(n * sizeof(long));
    long *out = malloc(n * sizeof(long));
    for (long i = 0; i < n; i++) {
        left[i] = 2 * i + 1 < n ? 2 * i + 1 : -1;
        right[i] = 2 * i + 2 < n ? 2 * i + 2 : -1;
    }
    long seed = 1469, check = 0;
    for (int round = 0; round < 200; round++) {
        for (long i = 0; i < n; i++) {
            seed = (seed * 1103515245L + 12345) % 2147483648L;
            val[i] = (seed / 65536) % 1000;
        }
        long sp = 0, oc = 0;
        stack[sp++] = 0;
        while (sp > 0) {
            long node = stack[--sp];
            long l = left[node], r = right[node];
            if ((l >= 0) != (r >= 0)) out[oc++] = val[l >= 0 ? l : r];
            if (l >= 0) stack[sp++] = l;
            if (r >= 0) stack[sp++] = r;
        }
        qsort(out, oc, sizeof(long), cmp_long);
        long sum = 0;
        for (long i = 0; i < oc; i++) sum += out[i];
        check = (check * 131 + oc * 100000 + sum) % 1000000007L;
    }
    printf("200 rounds of 100000 nodes: checksum %ld\n", check);
    free(left); free(right); free(val); free(stack); free(out);
    return 0;
}
