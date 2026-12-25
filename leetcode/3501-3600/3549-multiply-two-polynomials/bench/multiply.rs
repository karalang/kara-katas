// LeetCode #3549 bench -- Rust: the star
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

fn fft(re: &mut Vec<f64>, im: &mut Vec<f64>,
       invert: bool) {
    let n = re.len();
    // Bit-reversal permutation.
    let mut j: usize = 0;
    for i in 1..n {
        let mut bit = n / 2;
        while (j & bit) != 0 {
            j ^= bit;
            bit /= 2;
        }
        j ^= bit;
        if i < j {
            re.swap(i, j);
            im.swap(i, j);
        }
    }
    // Butterfly stages.
    let mut len: usize = 2;
    while len <= n {
        let ang = 2.0 * std::f64::consts::PI
            / (len as f64)
            * if invert { 1.0 } else { -1.0 };
        let wlen_re = ang.cos();
        let wlen_im = ang.sin();
        let mut i: usize = 0;
        while i < n {
            let mut w_re = 1.0;
            let mut w_im = 0.0;
            for k in 0..len / 2 {
                let u_re = re[i + k];
                let u_im = im[i + k];
                let v_re = re[i + k + len / 2]
                        * w_re
                    - im[i + k + len / 2] * w_im;
                let v_im = re[i + k + len / 2]
                        * w_im
                    + im[i + k + len / 2] * w_re;
                re[i + k] = u_re + v_re;
                im[i + k] = u_im + v_im;
                re[i + k + len / 2] = u_re - v_re;
                im[i + k + len / 2] = u_im - v_im;
                let next_w_re = w_re * wlen_re
                    - w_im * wlen_im;
                w_im = w_re * wlen_im
                    + w_im * wlen_re;
                w_re = next_w_re;
            }
            i += len;
        }
        len *= 2;
    }
    if invert {
        for i in 0..n {
            re[i] /= n as f64;
            im[i] /= n as f64;
        }
    }
}

fn multiply(poly1: &Vec<i64>,
            poly2: &Vec<i64>) -> Vec<i64> {
    if poly1.is_empty() || poly2.is_empty() {
        return Vec::new();
    }
    let need = poly1.len() + poly2.len() - 1;
    let mut size: usize = 1;
    while size < need {
        size *= 2;
    }
    let mut fa_re = vec![0.0; size];
    let mut fa_im = vec![0.0; size];
    for i in 0..poly1.len() {
        fa_re[i] = poly1[i] as f64;
    }
    let mut fb_re = vec![0.0; size];
    let mut fb_im = vec![0.0; size];
    for i in 0..poly2.len() {
        fb_re[i] = poly2[i] as f64;
    }
    fft(&mut fa_re, &mut fa_im, false);
    fft(&mut fb_re, &mut fb_im, false);
    for i in 0..size {
        let prod_re = fa_re[i] * fb_re[i]
            - fa_im[i] * fb_im[i];
        fa_im[i] = fa_re[i] * fb_im[i]
            + fa_im[i] * fb_re[i];
        fa_re[i] = prod_re;
    }
    fft(&mut fa_re, &mut fa_im, true);
    let mut ans: Vec<i64> = Vec::new();
    for i in 0..need {
        ans.push(fa_re[i].round() as i64);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn random_poly(seed: &mut i64, n: i64)
        -> Vec<i64> {
    let mut poly: Vec<i64> = Vec::new();
    for _i in 0..n {
        poly.push(next_random(seed) % 11 - 5);
    }
    poly
}

fn main() {
    let mut seed: i64 = 3549;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let poly1 = random_poly(&mut seed, 1024);
        let poly2 = random_poly(&mut seed, 1024);
        let ans = multiply(&poly1, &poly2);
        for c in ans.iter() {
            check = (check * 131 + *c + 1000000)
                % 1000000007;
        }
    }
    println!("100 cases: checksum {}", check);
}
