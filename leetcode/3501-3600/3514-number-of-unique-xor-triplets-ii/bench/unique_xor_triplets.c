// LeetCode #3514 bench -- C: the star arm
// (distinct values from a boolean present
// table, a boolean pair-XOR table, then
// the marked pairs walked against every
// distinct value, counting new triple
// XORs with an early stop at 2048) on 50
// random cases of 1500 values in 1..=1500
// from the LCG (seed 3514). Each case has
// roughly 940 distinct values, so the
// pair stage runs about 440000 iterations
// and the triple XORs saturate all 2048
// values. Generation is inside the timed
// region. The checksum folds in each
// answer.
#include <stdio.h>
#include <string.h>

#define N 1500
#define TABLE 2048

static int nums[N];
static int distinct[TABLE];
static unsigned char present[TABLE];
static unsigned char pair[TABLE];
static unsigned char triple[TABLE];

static long long unique_xor_triplets(void) {
    memset(present, 0, sizeof(present));
    for (int i = 0; i < N; i++)
        present[nums[i]] = 1;
    int d = 0;
    for (int v = 0; v < TABLE; v++)
        if (present[v])
            distinct[d++] = v;
    if (d == 0)
        return 0;
    memset(pair, 0, sizeof(pair));
    for (int i = 0; i < d; i++)
        for (int j = i; j < d; j++)
            pair[distinct[i] ^ distinct[j]] = 1;
    memset(triple, 0, sizeof(triple));
    long long count = 0;
    for (int p = 0; p < TABLE; p++) {
        if (pair[p]) {
            for (int i = 0; i < d; i++) {
                int t = p ^ distinct[i];
                if (!triple[t]) {
                    triple[t] = 1;
                    count++;
                }
            }
            if (count == TABLE)
                break;
        }
    }
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3514;
    long long check = 0;
    for (int c = 0; c < 50; c++) {
        for (int i = 0; i < N; i++)
            nums[i] = 1 + (int)(next_random(&seed) % 1500);
        long long got = unique_xor_triplets();
        check = (check * 131 + got % 1000000007)
            % 1000000007;
    }
    printf("50 random cases: checksum %lld\n", check);
    return 0;
}
