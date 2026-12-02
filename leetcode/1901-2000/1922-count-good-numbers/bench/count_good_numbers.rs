// LeetCode #1922: Count Good Numbers -- bench: the ★ arm, 1000000 calls,
// each number of places up to 10^15 drawn from the checksum so far

const MOD: i64 = 1000000007;

fn power(base: i64, exp: i64) -> i64 {
    let mut result = 1;
    let mut b = base % MOD;
    let mut e = exp;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    result
}

fn count_good_numbers(n: i64) -> i64 {
    power(5, (n + 1) / 2) * power(4, n / 2) % MOD
}

fn main() {
    let mut check: i64 = 0;
    for i in 0..1000000i64 {
        let n = 1 + (check * 1000003 + i * 7919) % 1000000000000000;
        check = (check * 31 + count_good_numbers(n)) % MOD;
    }
    println!("1000000 calls: checksum {}", check);
}
