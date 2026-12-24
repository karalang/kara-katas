// LeetCode #3474 bench -- C: the star arm (all 'a',
// T windows written and marked fixed, an F window that
// still equals str2 broken at its rightmost unfixed
// byte) on 12 cases of n = 10000, m = 200, cycling
// three shapes so every branch does real work: all-F
// against all-'a' (every F window matches until a flip
// breaks it), alternating T/F against "ab" repeated
// (T windows written, F windows mismatching at once),
// and all-T against all-'a' (every window written).
// The checksum folds in each answer's length and bytes.
#include <stdio.h>
#include <string.h>

#define N 10000
#define M 200
#define L (N + M - 1)

/* Returns the answer length, or 0 when impossible. */
static int generate_string(const char *str1, const char *str2, char *ans) {
    static char fixed[L];
    memset(ans, 'a', L);
    memset(fixed, 0, L);
    for (int i = 0; i < N; i++) {
        if (str1[i] == 'T') {
            for (int j = 0; j < M; j++) {
                if (fixed[i + j] && ans[i + j] != str2[j])
                    return 0;
                ans[i + j] = str2[j];
                fixed[i + j] = 1;
            }
        }
    }
    for (int i = 0; i < N; i++) {
        if (str1[i] == 'F') {
            int same = 1;
            for (int j = 0; j < M; j++) {
                if (ans[i + j] != str2[j]) {
                    same = 0;
                    break;
                }
            }
            if (same) {
                int flipped = 0;
                for (int j = i + M - 1; j >= i; j--) {
                    if (!fixed[j]) {
                        ans[j] = 'b';
                        flipped = 1;
                        break;
                    }
                }
                if (!flipped)
                    return 0;
            }
        }
    }
    return L;
}

static long long fold_answer(long long check, const char *ans, int len) {
    long long c = (check * 131 + len) % 1000000007;
    for (int i = 0; i < len; i++)
        c = (c * 131 + (unsigned char)ans[i]) % 1000000007;
    return c;
}

int main(void) {
    static char str1[N], str2[M], ans[L];
    long long check = 0;
    for (int c = 0; c < 12; c++) {
        if (c % 3 == 0) {
            memset(str1, 'F', N);
        } else if (c % 3 == 1) {
            for (int i = 0; i < N; i++)
                str1[i] = i % 2 == 0 ? 'T' : 'F';
        } else {
            memset(str1, 'T', N);
        }
        if (c % 3 == 1) {
            for (int i = 0; i < M; i++)
                str2[i] = i % 2 == 0 ? 'a' : 'b';
        } else {
            memset(str2, 'a', M);
        }
        int len = generate_string(str1, str2, ans);
        check = fold_answer(check, ans, len);
    }
    printf("12 cases: checksum %lld\n", check);
    return 0;
}
