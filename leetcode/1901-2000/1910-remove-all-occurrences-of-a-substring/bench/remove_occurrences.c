// LeetCode #1910 bench -- C: the star arm (stack of chars, suffix
// compare and truncate) on 200 rounds of 20000 chars over the
// alphabet abc from the LCG, part "abc".
#include <stdio.h>
#include <string.h>

#define N 20000

static char s[N];
static char stack[N];

int main(void) {
    const char *part = "abc";
    int plen = (int)strlen(part);
    long long seed = 1910;
    long long check = 0;
    for (int round = 0; round < 200; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            s[i] = (char)('a' + (seed / 65536) % 3);
        }
        int top = 0;
        for (int i = 0; i < N; i++) {
            stack[top++] = s[i];
            if (top >= plen && memcmp(stack + top - plen, part, plen) == 0) {
                top -= plen;
            }
        }
        check = (check * 131 + top) % 1000000007;
        for (int i = 0; i < top; i++) {
            check = (check * 131 + (unsigned char)stack[i]) % 1000000007;
        }
    }
    printf("200 rounds of 20000 chars: checksum %lld\n", check);
    return 0;
}
