// LeetCode #1894 bench -- Rust: the star arm (prefix sums, k modulo
// the round total, partition_point) on 50 rounds of 100000 students
// needing 1 to 100 chalk from the LCG, k = 1000000000.
fn chalk_replacer(chalk: &[i64], k: i64) -> i64 {
    let mut prefix: Vec<i64> = Vec::with_capacity(chalk.len());
    let mut acc: i64 = 0;
    for c in chalk {
        acc += c;
        prefix.push(acc);
    }
    let rem = k % acc;
    prefix.partition_point(|p| *p <= rem) as i64
}

fn main() {
    let mut seed: i64 = 1894;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let chalk: Vec<i64> = (0..100000)
            .map(|_| {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                1 + (seed / 65536) % 100
            })
            .collect();
        let got = chalk_replacer(&chalk, 1000000000);
        check = (check * 131 + got + 1) % 1000000007;
    }
    println!("50 rounds of 100000 students: checksum {}", check);
}
