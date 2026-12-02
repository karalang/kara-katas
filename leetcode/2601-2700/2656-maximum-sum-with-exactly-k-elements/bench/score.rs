// LeetCode #2656: Maximum Sum With Exactly K Elements -- the ★ arm in
// Rust, benched: the largest number found by one scan, the score in
// closed form, and the same workload as score.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn big(seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % 1000000000 + 1
}

fn maximize_sum(nums: &[i64], k: i64) -> i64 {
    let mut m = nums[0];
    for &v in nums {
        if v > m {
            m = v;
        }
    }
    k * m + k * (k - 1) / 2
}

fn main() {
    let n = 200000i64;
    let mut seed = 2656i64;
    let mut nums: Vec<i64> = (0..n).map(|_| big(&mut seed)).collect();
    let mut check: i64 = 0;
    for pass in 0..2000i64 {
        for _ in 0..100 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            let i = ((a * 32768 + b) % n) as usize;
            nums[i] = big(&mut seed);
        }
        let k = next_random(&mut seed) % 1000 + 1;
        let answer = maximize_sum(&nums, k);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    println!("2000 passes over 200000 numbers: checksum {}", check);
}
