// LeetCode #1813: Sentence Similarity III -- the bench in C: the ★ arm over
// 5 * 10^6 calls on 1000 pairs of sentences of up to 20 words, built once
// and drawn from the checksum so far.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    const char *at;
    size_t len;
} Word;

static Word *split(const char *s, size_t *count) {
    size_t n = 1;
    for (const char *p = s; *p; p++)
        if (*p == ' ')
            n++;
    Word *w = malloc(n * sizeof(Word));
    size_t k = 0;
    const char *start = s;
    for (const char *p = s;; p++) {
        if (*p == ' ' || *p == 0) {
            w[k].at = start;
            w[k].len = (size_t)(p - start);
            k++;
            start = p + 1;
            if (*p == 0)
                break;
        }
    }
    *count = n;
    return w;
}

static int same(Word a, Word b) { return a.len == b.len && memcmp(a.at, b.at, a.len) == 0; }

static int are_sentences_similar(const char *sentence1, const char *sentence2) {
    size_t ns, nl;
    Word *shortw = split(sentence1, &ns);
    Word *longw = split(sentence2, &nl);
    if (ns > nl) {
        Word *t = shortw;
        shortw = longw;
        longw = t;
        size_t tn = ns;
        ns = nl;
        nl = tn;
    }
    size_t front = 0;
    while (front < ns && same(shortw[front], longw[front]))
        front++;
    size_t back = 0;
    while (back < ns - front && same(shortw[ns - 1 - back], longw[nl - 1 - back]))
        back++;
    free(shortw);
    free(longw);
    return front + back == ns;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static char *join(const char **w, int64_t n) {
    char *s = malloc(64);
    size_t len = 0;
    for (int64_t k = 0; k < n; k++) {
        if (k > 0)
            s[len++] = ' ';
        size_t l = strlen(w[k]);
        memcpy(s + len, w[k], l);
        len += l;
    }
    s[len] = 0;
    return s;
}

int main(void) {
    const char *words[3] = {"a", "b", "A"};
    int64_t seed = 1813;
    char *pa[1000], *pb[1000];
    for (int p = 0; p < 1000; p++) {
        int64_t n = 1 + next_random(&seed) % 20;
        const char *longw[20], *shortw[20];
        for (int64_t k = 0; k < n; k++)
            longw[k] = words[next_random(&seed) % 3];
        int64_t cut = next_random(&seed) % n;
        int64_t taken = next_random(&seed) % (n - cut + 1);
        int64_t ns = 0;
        for (int64_t k = 0; k < n; k++)
            if (k < cut || k >= cut + taken)
                shortw[ns++] = longw[k];
        if (ns == 0)
            shortw[ns++] = longw[0];
        if (next_random(&seed) % 2 == 0) {
            int64_t at = next_random(&seed) % ns;
            shortw[at] = words[next_random(&seed) % 3];
        }
        pa[p] = join(shortw, ns);
        pb[p] = join(longw, n);
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 5000000; call++) {
        int64_t i = (check + call) % 1000;
        int answer = call % 2 == 0 ? are_sentences_similar(pa[i], pb[i]) : are_sentences_similar(pb[i], pa[i]);
        check = (check * 3 + (answer ? 1 : 2)) % 1000000007;
    }
    printf("5000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
