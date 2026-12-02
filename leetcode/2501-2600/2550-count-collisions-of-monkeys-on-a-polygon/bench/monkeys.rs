// LeetCode #2550 bench, Rust: the ★ arm (2^n - 2 by square-and-multiply
// modulo 10^9 + 7) over 100000 values of n, 10 passes.

const MOD: i64 = 1_000_000_007;

fn monkey_move(n: i64) -> i64 {
    let (mut power, mut base, mut e) = (1, 2, n);
    while e > 0 {
        if e % 2 == 1 {
            power = power * base % MOD;
        }
        base = base * base % MOD;
        e /= 2;
    }
    (power - 2 + MOD) % MOD
}

fn main() {
    let mut seed: i64 = 2550;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut values: Vec<i64> = Vec::new();
    for _ in 0..100000 {
        let a = next_random();
        values.push((a * 32768 + next_random()) % 999999998 + 3);
    }
    let n = values.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = check % n;
        for i in 0..n {
            let a = monkey_move(values[((start + i) % n) as usize]);
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    println!("10 passes over 100000 values of n: checksum {}", check);
}
