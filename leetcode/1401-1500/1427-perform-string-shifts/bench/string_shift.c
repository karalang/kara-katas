// LeetCode #1427 bench -- C: the star arm (net rotation by copying the
// two slices) on 50 rounds of a 100000-char string with 100000 shifts,
// LCG-drawn.
#include <stdio.h>
#include <string.h>

static char s[100001];
static char out[100001];
static int shift[100000][2];

int main(void) {
    const char *alphabet = "abcdefghijklmnopqrstuvwxyz";
    long long seed = 1427;
    long long check = 0;
    for (int round = 0; round < 50; round++) {
        for (int i = 0; i < 100000; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            s[i] = alphabet[(seed / 65536) % 26];
        }
        s[100000] = '\0';
        for (int i = 0; i < 100000; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            shift[i][0] = (int)((seed / 65536) % 2);
            seed = (seed * 1103515245 + 12345) % 2147483648;
            shift[i][1] = (int)((seed / 65536) % 1000);
        }
        long long net = 0;
        for (int i = 0; i < 100000; i++) {
            net += shift[i][0] == 0 ? shift[i][1] : -shift[i][1];
        }
        net = ((net % 100000) + 100000) % 100000;
        memcpy(out, s + net, 100000 - net);
        memcpy(out + 100000 - net, s, net);
        out[100000] = '\0';
        long long hash = 0;
        for (int i = 0; i < 100000; i++) {
            hash = (hash * 131 + (unsigned char)out[i]) % 1000000007;
        }
        check = (check * 131 + hash) % 1000000007;
    }
    printf("50 rounds of 100000 chars and 100000 shifts: checksum %lld\n", check);
    return 0;
}
