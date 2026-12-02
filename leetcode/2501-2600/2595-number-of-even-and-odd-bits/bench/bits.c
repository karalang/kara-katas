// LeetCode #2595: Number of Even and Odd Bits -- the ★ arm in C, benched:
// the same bit walk and the same workload as bits.kara (the two counts
// in a caller's array rather than a returned vector).

#include <stdint.h>
#include <stdio.h>

static void even_odd_bit(int64_t n, int64_t counts[2]) {
    counts[0] = counts[1] = 0;
    int64_t rest = n;
    int index = 0;
    while (rest > 0) {
        counts[index] += rest & 1;
        rest >>= 1;
        index ^= 1;
    }
}

int main(void) {
    int64_t check = 0;
    int64_t answer[2];
    for (int64_t sweep = 0; sweep < 20000; sweep++)
        for (int64_t n = 1; n <= 1000; n++) {
            even_odd_bit(n, answer);
            check = (check * 31 + answer[0] * 11 + answer[1] + sweep) % 1000000007;
        }
    printf("20000 sweeps over 1000 n: checksum %lld\n", (long long)check);
    return 0;
}
