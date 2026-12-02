// LeetCode #3125 bench -- the ★ arm: the highest power of two in n, read
// off its leading zeros, less one.

fn max_number(n: i64) -> i64 {
    let top = 1i64 << (63 - n.leading_zeros());
    top - 1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 2000000;
    let mut seed = 3125i64;
    let numbers: Vec<i64> = (0..count)
        .map(|_| {
            let wide = (next_random(&mut seed) << 45) + (next_random(&mut seed) << 30) + (next_random(&mut seed) << 15) + next_random(&mut seed);
            1 + (wide >> (next_random(&mut seed) % 60))
        })
        .collect();
    let mut check = 0i64;
    for _ in 0..5 {
        for &n in &numbers {
            check = (check * 31 + max_number(n) % 1000000007) % 1000000007;
        }
    }
    println!("{count} numbers, 5 rounds: checksum {check}");
}
