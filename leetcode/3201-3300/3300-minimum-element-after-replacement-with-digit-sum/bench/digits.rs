// LeetCode #3300 -- the bench, in Rust, the same as digits.kara: each
// value replaced by the sum of its digits, taken off the end with % 10
// and / 10, and the least of those kept.

fn digit_sum(value: i64) -> i64 {
    let mut rest = value;
    let mut sum = 0i64;
    while rest > 0 {
        sum += rest % 10;
        rest /= 10;
    }
    sum
}

fn min_element(nums: &[i64]) -> i64 {
    nums.iter().map(|&x| digit_sum(x)).min().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 2000 arrays of 100 values, the constraints' most, from 1 to 10000,
    // all drawn before any is answered, then answered 60 times over
    let mut seed = 3300i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..2000 {
        cases.push((0..100).map(|_| 1 + next_random(&mut seed) % 10000).collect());
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..60 {
        for nums in cases.iter() {
            let least = min_element(nums);
            total += least;
            check = (check * 31 + least) % 1000000007;
        }
    }
    println!("2000 arrays of 100 values, 60 rounds: least sum {}, checksum {}", total, check);
}
