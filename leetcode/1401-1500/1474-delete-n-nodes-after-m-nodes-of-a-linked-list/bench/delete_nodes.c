// LeetCode #1474 bench -- C: the star arm (index walk), same workload.
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    const long len = 100000, m = 3, n = 7;
    long *head = malloc(len * sizeof(long));
    long seed = 1474, check = 0;
    for (int round = 0; round < 200; round++) {
        for (long i = 0; i < len; i++) {
            seed = (seed * 1103515245L + 12345) % 2147483648L;
            head[i] = (seed / 65536) % 1000;
        }
        long kept = 0, sum = 0, i = 0;
        while (i < len) {
            for (long k = 0; k < m; k++) {
                if (i < len) { kept++; sum += head[i]; i++; }
            }
            i += n;
        }
        check = (check * 131 + kept * 100000 + sum % 100000) % 1000000007L;
    }
    printf("200 rounds of 100000 nodes: checksum %ld\n", check);
    free(head);
    return 0;
}
