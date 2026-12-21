// LeetCode #1426 bench -- C: the star arm (set membership) on 200
// rounds of 100000 numbers from 0 to 10000, drawn from the LCG. The
// set is a presence bitmap over the value range, cleared per round
// by the values seen.
#include <stdio.h>
#include <string.h>

static unsigned char seen[10002];
static int arr[100000];

int main(void) {
    long long seed = 1426;
    long long check = 0;
    for (int round = 0; round < 200; round++) {
        for (int i = 0; i < 100000; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            arr[i] = (int)((seed / 65536) % 10001);
            seen[arr[i]] = 1;
        }
        long long count = 0;
        for (int i = 0; i < 100000; i++) {
            if (seen[arr[i] + 1]) count++;
        }
        for (int i = 0; i < 100000; i++) seen[arr[i]] = 0;
        check = (check * 131 + count) % 1000000007;
    }
    printf("200 rounds of 100000 numbers: checksum %lld\n", check);
    return 0;
}
