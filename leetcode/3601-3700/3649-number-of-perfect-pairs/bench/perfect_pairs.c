#include <stdio.h>
#include <stdlib.h>
static int cmp(const void *a, const void *b) {
    long long x = *(const long long *)a, y = *(const long long *)b;
    return (x > y) - (x < y);
}
int main(void) {
    long long seed = 3649, check = 0;
    static long long mags[20000];
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < 20000; i++) {
            seed = (seed * 1103515245LL + 12345) % 2147483648LL;
            long long v = (seed / 65536) % 2000001 - 1000000;
            mags[i] = v < 0 ? -v : v;
        }
        qsort(mags, 20000, sizeof(long long), cmp);
        long long ans = 0; int right = 0;
        for (int i = 0; i < 20000; i++) {
            if (right < i + 1) right = i + 1;
            while (right < 20000 && mags[right] <= 2 * mags[i]) right++;
            ans += right - i - 1;
        }
        check = (check * 131 + ans) % 1000000007LL;
    }
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
