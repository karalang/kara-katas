// LeetCode #1969 bench: 10^6 calls of the ★ arm, each on the `p` from 1 to
// 60 the checksum so far picks.

const MOD: i64 = 1000000007;

// `base` to the power `e`, modulo `MOD`, by squaring
fn power(base: i64, e: i64) -> i64 {
    let mut result = 1;
    let mut b = base % MOD;
    let mut e = e;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    result
}

fn min_non_zero_product(p: i64) -> i64 {
    // the largest value times `2^p - 2` to the power of the number of
    // pairs, `2^(p - 1) - 1`
    let top = (1i64 << p) - 1;
    top % MOD * power(top - 1, (1i64 << (p - 1)) - 1) % MOD
}

fn main() {
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        check = (check * 31 + min_non_zero_product(check % 60 + 1)) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
