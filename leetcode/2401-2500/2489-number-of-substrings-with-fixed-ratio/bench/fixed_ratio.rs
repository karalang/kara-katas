// LeetCode #2489 bench -- Rust: the star arm (prefix
// balance counted in a HashMap) on 400 random cases from
// the LCG: 1..10000 bits each, then a ratio from the
// five-pair table.
use std::collections::HashMap;

fn fixed_ratio(s: &[u8], num1: i64, num2: i64) -> i64 {
    let mut seen: HashMap<i64, i64> = HashMap::new();
    seen.insert(0, 1);
    let mut balance: i64 = 0;
    let mut count: i64 = 0;
    for &b in s {
        balance += if b == b'0' { num2 } else { -num1 };
        count += seen.get(&balance).copied().unwrap_or(0);
        *seen.entry(balance).or_insert(0) += 1;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn ratio_of(idx: i64) -> (i64, i64) {
    [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2)][idx as usize]
}

fn main() {
    let mut seed: i64 = 2489;
    let mut check: i64 = 0;
    for _ in 0..400 {
        let n = 1 + next_random(&mut seed) % 10000;
        let bytes: Vec<u8> = (0..n)
            .map(|_| b'0' + (next_random(&mut seed) % 2) as u8)
            .collect();
        let (num1, num2) = ratio_of(next_random(&mut seed) % 5);
        let got = fixed_ratio(&bytes, num1, num2);
        check = (check * 131 + got) % 1000000007;
    }
    println!("400 random cases: checksum {}", check);
}
