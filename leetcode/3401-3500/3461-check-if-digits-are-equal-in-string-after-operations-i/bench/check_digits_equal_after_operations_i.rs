// LeetCode #3461 bench -- Rust: the star arm (binomial
// coefficients modulo 10 via Lucas's theorem mod 2 and
// mod 5, lifted by CRT) on 2000 random digit strings from
// the LCG, each 800..1600 digits -- far past the stated
// 100-digit constraint, which is where skipping the
// quadratic simulation pays. The checksum folds in each
// answer.

fn small_binom(n: i64, k: i64) -> i64 {
    if k < 0 || k > n {
        return 0;
    }
    let kk = if k > n - k { n - k } else { k };
    let mut r: i64 = 1;
    for t in 1..kk + 1 {
        r = r * (n - kk + t) / t;
    }
    r
}

fn binom_mod10(m: i64, i: i64) -> i64 {
    let mod2 = if (i & m) == i { 1 } else { 0 };
    let mut mod5: i64 = 1;
    let mut mm = m;
    let mut ii = i;
    while mm > 0 || ii > 0 {
        let md = mm % 5;
        let id = ii % 5;
        if id > md {
            mod5 = 0;
            break;
        }
        mod5 = mod5 * small_binom(md, id) % 5;
        mm /= 5;
        ii /= 5;
    }
    if mod5 % 2 == mod2 { mod5 } else { mod5 + 5 }
}

fn has_same_digits(s: &str) -> bool {
    let digits: Vec<i64> = s.bytes().map(|b| (b - b'0') as i64).collect();
    let m = digits.len() as i64 - 2;
    let coeffs: Vec<i64> = (0..m + 1).map(|i| binom_mod10(m, i)).collect();
    let left: i64 = coeffs.iter().zip(digits.iter()).map(|(c, d)| c * d).sum::<i64>() % 10;
    let right: i64 = coeffs.iter().zip(digits.iter().skip(1)).map(|(c, d)| c * d).sum::<i64>() % 10;
    left == right
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3461;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 800 + next_random(&mut seed) % 801;
        let bytes: Vec<u8> = (0..n)
            .map(|_| b'0' + (next_random(&mut seed) % 10) as u8)
            .collect();
        let s = String::from_utf8(bytes).unwrap();
        check = (check * 131 + if has_same_digits(&s) { 1 } else { 0 }) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
