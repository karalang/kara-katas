// LeetCode #1426 bench -- Rust: the ★ arm (HashSet membership) on 200
// rounds of 100000 numbers from 0 to 10000, drawn from the LCG.
use std::collections::HashSet;

fn count_elements(arr: &[i32]) -> i32 {
    let seen: HashSet<i32> = arr.iter().copied().collect();
    arr.iter().filter(|x| seen.contains(&(*x + 1))).count() as i32
}

fn main() {
    let mut seed: i64 = 1426;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut arr = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            arr.push(((seed / 65536) % 10001) as i32);
        }
        check = (check * 131 + count_elements(&arr) as i64) % 1000000007;
    }
    println!("200 rounds of 100000 numbers: checksum {}", check);
}
