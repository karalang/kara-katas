// LeetCode #1842 bench -- C: the star arm (next permutation of the
// first half, mirrored) on 20000 rounds of a 1000-digit palindrome
// whose half is 500 digits drawn from the LCG, the first nonzero.
#include <stdio.h>
#include <string.h>

static unsigned char half[500];
static unsigned char num[1000];
static unsigned char out[1000];

int main(void) {
    long long seed = 1842;
    long long check = 0;
    for (int round = 0; round < 20000; round++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        half[0] = (unsigned char)('1' + (seed / 65536) % 9);
        for (int k = 1; k < 500; k++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            half[k] = (unsigned char)('0' + (seed / 65536) % 10);
        }
        memcpy(num, half, 500);
        for (int k = 0; k < 500; k++) num[500 + k] = half[499 - k];
        memcpy(out, num, 500);
        int i = 498;
        while (i >= 0 && out[i] >= out[i + 1]) i--;
        int len = 0;
        if (i >= 0) {
            int j = 499;
            while (out[j] <= out[i]) j--;
            unsigned char tmp = out[i];
            out[i] = out[j];
            out[j] = tmp;
            for (int a = i + 1, b = 499; a < b; a++, b--) {
                tmp = out[a];
                out[a] = out[b];
                out[b] = tmp;
            }
            for (int k = 0; k < 500; k++) out[500 + k] = out[499 - k];
            len = 1000;
        }
        check = (check * 131 + len) % 1000000007;
        for (int k = 0; k < len; k++) {
            check = (check * 131 + out[k]) % 1000000007;
        }
    }
    printf("20000 rounds of 1000 digits: checksum %lld\n", check);
    return 0;
}
