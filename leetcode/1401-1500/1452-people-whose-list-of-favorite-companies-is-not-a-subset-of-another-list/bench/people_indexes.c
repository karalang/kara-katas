// LeetCode #1452 bench -- C: 100-bit company masks + subset test,
// same workload (companies are integer ids; Kara uses "c<id>" strings).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
int main(void) {
    long seed = 1452;
    long check = 0;
    static uint64_t lo[1000], hi[1000];
    for (int round = 0; round < 50; round++) {
        for (int p = 0; p < 1000; p++) {
            seed = (seed * 1103515245L + 12345) % 2147483648L;
            long size = 1 + (seed / 65536) % 8;
            uint64_t a = 0, b = 0;
            for (long s = 0; s < size; s++) {
                seed = (seed * 1103515245L + 12345) % 2147483648L;
                long id = (seed / 65536) % 100;
                if (id < 64) a |= 1ULL << id; else b |= 1ULL << (id - 64);
            }
            lo[p] = a; hi[p] = b;
        }
        for (int i = 0; i < 1000; i++) {
            int covered = 0;
            for (int j = 0; j < 1000; j++) {
                if (i != j && (lo[i] & ~lo[j]) == 0 && (hi[i] & ~hi[j]) == 0) covered = 1;
            }
            if (!covered) check = (check * 131 + i + 1) % 1000000007L;
        }
        check = (check * 131 + 7) % 1000000007L;
    }
    printf("50 rounds of 1000 people: checksum %ld\n", check);
    return 0;
}
