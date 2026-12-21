// LeetCode #1485 bench -- C: the star arm, same workload. The
// original->clone map is a direct-index array (indices are dense).
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const long n = 100000;
    long *left = malloc(n*sizeof(long)), *right = malloc(n*sizeof(long));
    long *val = malloc(n*sizeof(long)), *random = malloc(n*sizeof(long));
    long *map = malloc(n*sizeof(long)), *cval = malloc(n*sizeof(long));
    long *cleft = malloc(n*sizeof(long)), *cright = malloc(n*sizeof(long));
    long *crandom = malloc(n*sizeof(long)), *inv = malloc(n*sizeof(long));
    long *stack = malloc(n*sizeof(long));
    for (long i = 0; i < n; i++) {
        left[i] = 2*i+1 < n ? 2*i+1 : -1;
        right[i] = 2*i+2 < n ? 2*i+2 : -1;
    }
    long seed = 1485, check = 0;
    for (int round = 0; round < 200; round++) {
        for (long i = 0; i < n; i++) { seed = (seed*1103515245L+12345)%2147483648L; val[i] = (seed/65536)%1000; }
        for (long i = 0; i < n; i++) { seed = (seed*1103515245L+12345)%2147483648L; random[i] = (seed/65536)%(n+1)-1; }
        long sp = 0, cn = 0;
        stack[sp++] = 0;
        while (sp > 0) {
            long node = stack[--sp];
            map[node] = cn;
            cval[cn++] = val[node];
            if (right[node] >= 0) stack[sp++] = right[node];
            if (left[node] >= 0) stack[sp++] = left[node];
        }
        for (long i = 0; i < n; i++) {
            long c = map[i];
            cleft[c] = left[i] >= 0 ? map[left[i]] : -1;
            cright[c] = right[i] >= 0 ? map[right[i]] : -1;
            crandom[c] = random[i] >= 0 ? map[random[i]] : -1;
            inv[c] = i;
        }
        for (long i = 0; i < n; i++) {
            long c = map[i];
            long quad[4] = { cval[c],
                cleft[c] >= 0 ? inv[cleft[c]] : -1,
                cright[c] >= 0 ? inv[cright[c]] : -1,
                crandom[c] >= 0 ? inv[crandom[c]] : -1 };
            for (int k = 0; k < 4; k++) check = (check*131 + quad[k] + 100) % 1000000007L;
        }
    }
    printf("200 rounds of 100000 nodes: checksum %ld\n", check);
    return 0;
}
