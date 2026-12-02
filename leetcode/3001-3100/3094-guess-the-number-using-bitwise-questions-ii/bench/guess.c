// LeetCode #3094 bench -- the ★ arm's mirror: the zeros counted with 0,
// each bit asked once and again to flip n back.
#include <stdio.h>
#include <stdlib.h>

typedef struct { long long n; } Api;

static long long common_bits(Api *api, long long num) {
    long long same = 0;
    for (int i = 0; i < 30; i++)
        if (((api->n >> i) & 1) == ((num >> i) & 1)) same++;
    api->n ^= num;
    return same;
}

static long long find_number(Api *api) {
    long long zeros = common_bits(api, 0);
    long long n = 0;
    for (int i = 0; i < 30; i++) {
        if (common_bits(api, 1LL << i) > zeros) n |= 1LL << i;
        common_bits(api, 1LL << i);
    }
    return n;
}

static long long seed = 3094;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int count = 30000;
    long long *hidden = malloc(sizeof(long long) * count);
    for (int k = 0; k < count; k++) {
        long long hi = next_random();
        hidden[k] = (hi << 15 | next_random()) % (1LL << 30);
    }
    long long check = 0;
    for (int k = 0; k < count; k++) {
        Api api = {hidden[k]};
        check = (check * 31 + find_number(&api)) % 1000000007;
    }
    printf("%d hidden numbers: checksum %lld\n", count, check);
    free(hidden);
    return 0;
}
