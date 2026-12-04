// LeetCode #3304 -- the bench, in C, the same as character.kara: the
// character at 0-based index k - 1 has been shifted once for every 1 bit
// of k - 1, so the answer is 'a' moved on by that many letters.
#include <stdint.h>
#include <stdio.h>

static char kth_character(int64_t k) {
    int64_t shifts = __builtin_popcountll((uint64_t)(k - 1)) % 26;
    return (char)('a' + shifts);
}

int main(void) {
    // every k from 1 to 500, the constraints' range, 36000 times over
    int64_t check = 0;
    for (int round = 0; round < 36000; round++) {
        for (int64_t k = 1; k <= 500; k++) {
            check = (check * 31 + kth_character(k)) % 1000000007;
        }
    }
    printf("36000 rounds of k from 1 to 500: checksum %lld\n", (long long)check);
    return 0;
}
