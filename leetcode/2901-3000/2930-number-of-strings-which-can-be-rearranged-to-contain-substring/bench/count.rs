// LeetCode #2930: Number of Strings Which Can Be Rearranged to Contain
// Substring -- the bench's Rust mirror (see count.kara).
const MOD: i64 = 1000000007;

fn power(base: i64, exp: i64) -> i64 {
    let mut result = 1;
    let mut b = base % MOD;
    let mut e = exp;
    while e > 0 {
        if e & 1 == 1 {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e >>= 1;
    }
    result
}

// strings of `e` and `others` other letters with at most one `e`
fn few_e(others: i64, n: i64) -> i64 {
    (power(others, n) + n % MOD * power(others, n - 1)) % MOD
}

fn string_count(n: i64) -> i64 {
    let short = 2 * power(25, n) + few_e(25, n) - power(24, n) - 2 * few_e(24, n) + few_e(23, n);
    ((power(26, n) - short) % MOD + 2 * MOD) % MOD
}

fn main() {
    let rounds = 6i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for n in 1..=100000 {
            check = (check * 31 + string_count(n) + round) % 1000000007;
        }
    }
    println!("100000 lengths, {rounds} rounds: checksum {check}");
}
