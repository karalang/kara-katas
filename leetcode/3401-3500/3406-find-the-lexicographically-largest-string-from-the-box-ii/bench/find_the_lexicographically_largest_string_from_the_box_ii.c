// LeetCode #3406 bench -- C: the star arm (the largest
// suffix by the two-pointer scan, cut to
// limit = n - num_friends + 1 letters) on 200 random words
// from the LCG: length 45000..50000 over the full alphabet,
// num_friends = n / 2, so the cut is about half the word.
// The checksum folds in the sum of each answer's bytes.
#include <stdio.h>
#include <stdlib.h>

static long long answer_byte_sum(const unsigned char *word, long long n,
                                 long long num_friends) {
    long long limit = n - num_friends + 1;
    long long i = 0, j = 1, k = 0;
    if (num_friends == 1) {
        i = 0;
        limit = n;
    } else {
        while (j + k < n) {
            if (word[i + k] == word[j + k]) {
                k++;
            } else if (word[i + k] < word[j + k]) {
                i = i + k + 1 > j ? i + k + 1 : j;
                j = i + 1;
                k = 0;
            } else {
                j = j + k + 1;
                k = 0;
            }
        }
    }
    long long end = i + limit < n ? i + limit : n;
    long long got = 0;
    for (long long t = i; t < end; t++) {
        got += word[t];
    }
    return got;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3406;
    long long check = 0;
    unsigned char *word = malloc(50000);
    for (int c = 0; c < 200; c++) {
        long long n = 45000 + next_random(&seed) % 5001;
        for (long long t = 0; t < n; t++) {
            word[t] = (unsigned char)('a' + next_random(&seed) % 26);
        }
        check = (check * 131 + answer_byte_sum(word, n, n / 2)) % 1000000007;
    }
    free(word);
    printf("200 random cases: checksum %lld\n", check);
    return 0;
}
