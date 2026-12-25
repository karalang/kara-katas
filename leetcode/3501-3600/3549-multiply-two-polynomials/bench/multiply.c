// LeetCode #3549 bench -- C: the star
// arm (iterative FFT convolution) on 100
// polynomial pairs generated in the loop
// from the LCG (seed 3549). Each pair has
// two length-1024 polynomials with
// coefficients in -5..=5 (poly1 drawn
// first, then poly2), so the transform
// size is 2048 and every answer
// coefficient is at most 1024 * 25 =
// 25600 in magnitude, well inside exact
// f64 FFT rounding. Generation is inside
// the timed region. The checksum folds
// every answer coefficient in order as
// check = (check * 131 + got + 1000000) %
// 1000000007.

#include <stdio.h>
#include <stdlib.h>

// Square root of a value in [0, 1] by
// Newton iteration from 1; 60 steps are
// far past double precision at these
// magnitudes, and this runs only once
// per butterfly stage.
static double sqrt_unit(double x) {
    if (x == 0.0) return 0.0;
    double y = 1.0;
    for (int i = 0; i < 60; i++)
        y = (y + x / y) / 2.0;
    return y;
}

static void fft(double *re, double *im,
                long long n, int invert) {
    // Bit-reversal permutation.
    long long j = 0;
    for (long long i = 1; i < n; i++) {
        long long bit = n / 2;
        while ((j & bit) != 0) {
            j ^= bit;
            bit /= 2;
        }
        j ^= bit;
        if (i < j) {
            double tmp_re = re[i];
            re[i] = re[j];
            re[j] = tmp_re;
            double tmp_im = im[i];
            im[i] = im[j];
            im[j] = tmp_im;
        }
    }
    // Butterfly stages. The stage twiddle
    // exp(+-2 pi i / len) is carried by the
    // half-angle recurrence from len = 2
    // (cos = -1, sin = 0) instead of cos/sin,
    // so the file links without -lm, which
    // bench.sh does not pass; the square
    // roots are Newton iterations below.
    double wlen_re = -1.0;
    double wlen_im = 0.0;
    for (long long len = 2; len <= n;
         len *= 2) {
        if (len > 2) {
            double next_re = sqrt_unit(
                (1.0 + wlen_re) / 2.0);
            double next_im = sqrt_unit(
                (1.0 - wlen_re) / 2.0);
            wlen_re = next_re;
            wlen_im = invert ? next_im
                             : -next_im;
        }
        for (long long i = 0; i < n;
             i += len) {
            double w_re = 1.0;
            double w_im = 0.0;
            for (long long k = 0; k < len / 2;
                 k++) {
                double u_re = re[i + k];
                double u_im = im[i + k];
                double v_re =
                    re[i + k + len / 2] * w_re
                    - im[i + k + len / 2] * w_im;
                double v_im =
                    re[i + k + len / 2] * w_im
                    + im[i + k + len / 2] * w_re;
                re[i + k] = u_re + v_re;
                im[i + k] = u_im + v_im;
                re[i + k + len / 2] =
                    u_re - v_re;
                im[i + k + len / 2] =
                    u_im - v_im;
                double next_w_re =
                    w_re * wlen_re
                    - w_im * wlen_im;
                w_im = w_re * wlen_im
                    + w_im * wlen_re;
                w_re = next_w_re;
            }
        }
    }
    if (invert) {
        for (long long i = 0; i < n; i++) {
            re[i] /= (double)n;
            im[i] /= (double)n;
        }
    }
}

static long long *multiply(
        const long long *poly1, long long n1,
        const long long *poly2, long long n2,
        long long *need_out) {
    if (n1 == 0 || n2 == 0) {
        *need_out = 0;
        return NULL;
    }
    long long need = n1 + n2 - 1;
    long long size = 1;
    while (size < need) size *= 2;
    double *fa_re =
        calloc((size_t)size, sizeof(double));
    double *fa_im =
        calloc((size_t)size, sizeof(double));
    double *fb_re =
        calloc((size_t)size, sizeof(double));
    double *fb_im =
        calloc((size_t)size, sizeof(double));
    for (long long i = 0; i < n1; i++)
        fa_re[i] = (double)poly1[i];
    for (long long i = 0; i < n2; i++)
        fb_re[i] = (double)poly2[i];
    fft(fa_re, fa_im, size, 0);
    fft(fb_re, fb_im, size, 0);
    for (long long i = 0; i < size; i++) {
        double prod_re =
            fa_re[i] * fb_re[i]
            - fa_im[i] * fb_im[i];
        fa_im[i] = fa_re[i] * fb_im[i]
            + fa_im[i] * fb_re[i];
        fa_re[i] = prod_re;
    }
    fft(fa_re, fa_im, size, 1);
    long long *ans =
        malloc((size_t)need * sizeof(long long));
    for (long long i = 0; i < need; i++) {
        double x = fa_re[i];
        ans[i] = (long long)(x >= 0.0
            ? x + 0.5 : x - 0.5);
    }
    free(fa_re);
    free(fa_im);
    free(fb_re);
    free(fb_im);
    *need_out = need;
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345LL)
        % 2147483648LL;
    return *seed / 65536LL;
}

static void random_poly(long long *seed,
                        long long *poly,
                        long long n) {
    for (long long i = 0; i < n; i++)
        poly[i] = next_random(seed) % 11 - 5;
}

int main(void) {
    long long seed = 3549;
    long long check = 0;
    static long long poly1[1024];
    static long long poly2[1024];
    for (long long c = 0; c < 100; c++) {
        random_poly(&seed, poly1, 1024);
        random_poly(&seed, poly2, 1024);
        long long need = 0;
        long long *ans = multiply(
            poly1, 1024, poly2, 1024, &need);
        for (long long i = 0; i < need; i++)
            check = (check * 131 + ans[i]
                + 1000000LL) % 1000000007LL;
        free(ans);
    }
    printf("100 cases: checksum %lld\n",
           check);
    return 0;
}
