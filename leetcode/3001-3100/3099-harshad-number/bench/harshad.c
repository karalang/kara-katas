// LeetCode #3099 bench -- the ★ arm's mirror: the digits peeled off with
// % 10 and / 10 and summed, then x tested against the sum.
#include <stdio.h>

static long long sum_of_the_digits_of_harshad_number(long long x) {
    long long digits = 0;
    long long rest = x;
    while (rest > 0) {
        digits += rest % 10;
        rest /= 10;
    }
    return x % digits == 0 ? digits : -1;
}

int main(void) {
    const long long limit = 8000000;
    long long total = 0, check = 0;
    for (long long x = 1; x <= limit; x++) {
        long long answer = sum_of_the_digits_of_harshad_number(x);
        total += answer;
        check = (check * 31 + answer + 1) % 1000000007;
    }
    printf("1 to %lld: answer sum %lld, checksum %lld\n", limit, total, check);
    return 0;
}
