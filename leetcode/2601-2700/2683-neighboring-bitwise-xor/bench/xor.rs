// LeetCode #2683: Neighboring Bitwise XOR -- benchmark. The ★ arm's test:
// the derived values XORed together, an original existing when that is
// 0. The same workload as xor.kara.

fn does_valid_array_exist(derived: &[i64]) -> bool {
    let mut x = 0;
    for &d in derived.iter() {
        x ^= d;
    }
    x == 0
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn main() {
    let n = 1000000;
    let mut seed = 2683;
    let mut derived: Vec<i64> = Vec::new();
    for _ in 0..n {
        derived.push(next_random(&mut seed) % 2);
    }
    let mut check = 0i64;
    for pass in 0..500 {
        let flips = next_random(&mut seed) % 1000 + 1;
        for _ in 0..flips {
            let i = place(&mut seed, n) as usize;
            derived[i] = 1 - derived[i];
        }
        let a = does_valid_array_exist(&derived);
        check = (check * 1009 + if a { 2 } else { 1 } + pass) % 1000000007;
    }
    println!("500 passes over 1000000 values: checksum {}", check);
}
