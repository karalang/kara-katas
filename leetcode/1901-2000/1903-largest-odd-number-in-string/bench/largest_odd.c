// LeetCode #1903 bench -- C: the star arm (five `strrchr` probes
// and a slice) on 50 rounds of 100000 mostly-even digits with the
// only odd digit at index 9, so every probe scans nearly the whole
// string and the sliced answer is short.
#include <stdio.h>
#include <string.h>

#define N 100000

static char num[N + 1];

int main(void) {
    long long seed = 1903;
    long long check = 0;
    for (int round = 0; round < 50; round++) {
        for (int i = 0; i < N; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            long long r = seed / 65536;
            long long d = i == 9 ? 7 : i == 0 ? 2 + (r % 4) * 2 : (r % 5) * 2;
            num[i] = (char)('0' + d);
        }
        num[N] = '\0';
        long long at = -1;
        for (const char *p = "13579"; *p; p++) {
            const char *hit = strrchr(num, *p);
            if (hit && hit - num > at) {
                at = hit - num;
            }
        }
        long long len = at + 1;
        long long digit_sum = 0;
        for (long long i = 0; i < len; i++) {
            digit_sum += num[i] - '0';
        }
        check = (check * 131 + len * 1000 + digit_sum) % 1000000007;
    }
    printf("50 rounds of 100000 digits: checksum %lld\n", check);
    return 0;
}
