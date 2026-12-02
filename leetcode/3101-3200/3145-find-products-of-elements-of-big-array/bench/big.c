// LeetCode #3145 -- the ★ arm in C: a product of powers of two is 2 to
// the sum of their exponents; the sum over the first k elements comes
// from the numbers below n, found by binary search on their set bits,
// plus the lowest bits of n itself.
#include <stdint.h>
#include <stdio.h>

static void below(int64_t n, int64_t *bits, int64_t *positions) {
    *bits = 0;
    *positions = 0;
    for (int64_t b = 0; b < 50; b++) {
        int64_t run = (int64_t)1 << b;
        int64_t part = (n % (2 * run)) - run;
        int64_t set = (n >> (b + 1)) * run + (part > 0 ? part : 0);
        *bits += set;
        *positions += set * b;
    }
}

static int64_t exponent_sum(int64_t k) {
    int64_t low = 0, high = (int64_t)1 << 50, bits, sum;
    while (low < high) {
        int64_t mid = (low + high + 1) / 2;
        below(mid, &bits, &sum);
        if (bits <= k) low = mid; else high = mid - 1;
    }
    below(low, &bits, &sum);
    int64_t left = k - bits;
    for (int64_t b = 0; left > 0; b++) {
        if ((low >> b) & 1) {
            sum += b;
            left--;
        }
    }
    return sum;
}

static int64_t power_of_two(int64_t exponent, int64_t modulus) {
    int64_t result = 1 % modulus, base = 2 % modulus, e = exponent;
    while (e > 0) {
        if (e % 2 == 1) result = result * base % modulus;
        base = base * base % modulus;
        e /= 2;
    }
    return result;
}

static int64_t seed = 3145;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t draw(int64_t top) {
    int64_t value = 0;
    for (int i = 0; i < 4; i++) value = value * 32768 + next_random();
    return value % top;
}

int main(void) {
    static int64_t batches[4][500][3];
    int64_t far = 1000000000000000LL;
    for (int t = 0; t < 4; t++) {
        for (int q = 0; q < 500; q++) {
            int64_t from = draw(far + 1);
            int64_t to = from + draw(far);
            if (to > far) to = far;
            batches[t][q][0] = from;
            batches[t][q][1] = to;
            batches[t][q][2] = 1 + draw(100000);
        }
    }
    int64_t check = 0;
    for (int r = 0; r < 2; r++)
        for (int t = 0; t < 4; t++)
            for (int q = 0; q < 500; q++) {
                int64_t *x = batches[t][q];
                int64_t a = power_of_two(exponent_sum(x[1] + 1) - exponent_sum(x[0]), x[2]);
                check = (check * 31 + a) % 1000000007;
            }
    printf("4 batches of 500 queries, 2 rounds: checksum %lld\n", (long long)check);
    return 0;
}
