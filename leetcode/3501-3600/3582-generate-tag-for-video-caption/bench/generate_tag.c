/* * Bench for LeetCode #3582: the star arm on 100000 captions of
 * length 150 (the constraint ceiling), generated in the loop from
 * the LCG (seed 3582, continuing across cases): each character
 * from one draw t -- a space when t % 8 == 0, otherwise the
 * letter (t / 8) % 26, uppercase exactly when (t / 208) % 2 == 1
 * -- so most tags hit the 100-character truncation. Generation is
 * inside the timed region for every implementation. The sink
 * folds every tag as in the harness: its length, then each
 * character's code, every step check = (check * 131 + got %
 * 1000000007 + 1) % 1000000007, and prints "100000 cases:
 * checksum N". */

#include <stdio.h>

typedef long long i64;

/* The star arm: one scan, in_word / seen_word
 * flags, stop at 100 characters. Writes the
 * tag into out (101 bytes) and returns its
 * length. */
static i64 generate_tag(const char *caption,
                        char *out) {
    i64 n = 0;
    out[n++] = '#';
    int in_word = 0;
    int seen_word = 0;
    for (i64 i = 0; caption[i] != '\0'; i++) {
        if (n >= 100) {
            break;
        }
        char c = caption[i];
        int alpha = (c >= 'a' && c <= 'z')
            || (c >= 'A' && c <= 'Z');
        if (alpha) {
            if (in_word) {
                out[n++] = (c >= 'A' && c <= 'Z')
                    ? (char)(c + 32) : c;
            } else if (seen_word) {
                out[n++] = (c >= 'a' && c <= 'z')
                    ? (char)(c - 32) : c;
                in_word = 1;
            } else {
                out[n++] = (c >= 'A' && c <= 'Z')
                    ? (char)(c + 32) : c;
                seen_word = 1;
                in_word = 1;
            }
        } else {
            in_word = 0;
        }
    }
    out[n] = '\0';
    return n;
}

static i64 fold_check(i64 check, i64 got) {
    return (check * 131 + got % 1000000007LL + 1)
        % 1000000007LL;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    i64 seed = 3582;
    i64 check = 0;
    char caption[151];
    char tag[101];
    for (int c = 0; c < 100000; c++) {
        for (int i = 0; i < 150; i++) {
            i64 t = next_random(&seed);
            if (t % 8 == 0) {
                caption[i] = ' ';
            } else if ((t / 208) % 2 == 0) {
                caption[i] =
                    (char)(97 + (t / 8) % 26);
            } else {
                caption[i] =
                    (char)(65 + (t / 8) % 26);
            }
        }
        caption[150] = '\0';
        i64 n = generate_tag(caption, tag);
        check = fold_check(check, n);
        for (i64 i = 0; i < n; i++) {
            check = fold_check(check,
                (unsigned char)tag[i]);
        }
    }
    printf("100000 cases: checksum %lld\n", check);
    return 0;
}
