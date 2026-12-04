// LeetCode #3325 -- the bench in C, the ★ arm: one sliding window; for
// each end, the start moves on while the end's letter occurs k times in
// the window, and every start before it is counted. 640 words of 3000
// letters, 20 questions each.
#include <stdint.h>
#include <stdio.h>

static int64_t number_of_substrings(const char *s, int64_t n, int64_t k) {
    int64_t count[26] = {0};
    int64_t left = 0, total = 0;
    for (int64_t i = 0; i < n; i++) {
        int c = s[i] - 'a';
        count[c]++;
        while (count[c] >= k) {
            count[s[left] - 'a']--;
            left++;
        }
        total += left;
    }
    return total;
}

static int64_t seed = 3325;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 640 words of 3000 letters, the constraints' most, each from the
    // first 1 to 26 letters, each asked for 20 values of k from 1 to 100,
    // all drawn before any is answered
    enum { WORDS = 640, N = 3000, QUESTIONS = 20 };
    static char words[WORDS][N + 1];
    static int64_t ks[WORDS][QUESTIONS];
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    for (int w = 0; w < WORDS; w++) {
        int64_t top = 1 + next_random() % 26;
        for (int i = 0; i < N; i++) words[w][i] = letters[next_random() % top];
        words[w][N] = 0;
        for (int q = 0; q < QUESTIONS; q++) ks[w][q] = 1 + next_random() % 100;
    }
    int64_t total = 0, check = 0;
    for (int w = 0; w < WORDS; w++) {
        for (int q = 0; q < QUESTIONS; q++) {
            int64_t count = number_of_substrings(words[w], N, ks[w][q]);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    printf("%d words of 3000 letters, 20 questions each: sum %lld, checksum %lld\n", WORDS,
           (long long)total, (long long)check);
    return 0;
}
