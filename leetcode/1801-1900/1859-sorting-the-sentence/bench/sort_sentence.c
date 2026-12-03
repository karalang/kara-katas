// LeetCode #1859: Sorting the Sentence -- the bench in C: the ★ arm over
// 1000000 calls on 1000 shuffled sentences of 9 words of 1 to 20 letters,
// built once, each call's sentence drawn from the checksum so far. Each
// call is handed a pointer to the sentence, not a copy, and returns a new
// string the caller frees.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *sort_sentence(const char *s) {
    // each slot's word, as where it starts in `s` and its length
    size_t start[9], len[9];
    int count = 0;
    size_t n = strlen(s);
    size_t from = 0;
    for (size_t i = 0; i <= n; i++) {
        if (i == n || s[i] == ' ') {
            int place = s[i - 1] - '1';
            start[place] = from;
            len[place] = i - 1 - from;
            count++;
            from = i + 1;
        }
    }
    char *out = malloc(n + 1);
    size_t at = 0;
    for (int k = 0; k < count; k++) {
        if (k > 0) out[at++] = ' ';
        memcpy(out + at, s + start[k], len[k]);
        at += len[k];
    }
    out[at] = 0;
    return out;
}

static int64_t seed = 1859;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char sentences[1000][200];

int main(void) {
    for (int s = 0; s < 1000; s++) {
        int order[9];
        for (int k = 0; k < 9; k++) order[k] = k + 1;
        for (int k = 8; k > 0; k--) {
            int j = (int)(next_random() % (k + 1));
            int t = order[k]; order[k] = order[j]; order[j] = t;
        }
        size_t at = 0;
        for (int w = 0; w < 9; w++) {
            if (w > 0) sentences[s][at++] = ' ';
            int64_t letters = 1 + next_random() % 20;
            for (int64_t l = 0; l < letters; l++) {
                int64_t r = next_random() % 52;
                sentences[s][at++] = (char)(r < 26 ? 65 + r : 71 + r);
            }
            sentences[s][at++] = (char)('0' + order[w]);
        }
        sentences[s][at] = 0;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 1000000; call++) {
        char *out = sort_sentence(sentences[(check * 7 + call) % 1000]);
        int64_t n = (int64_t)strlen(out);
        check = (check * 31 + n + (unsigned char)out[n / 2]) % 1000000007;
        free(out);
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
