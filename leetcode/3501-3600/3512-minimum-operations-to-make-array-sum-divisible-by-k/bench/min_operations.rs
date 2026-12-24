// LeetCode #3512 bench -- Rust: the star arm
// (iter().sum::<i64>() % k) on 2000 random
// arrays of length 1000 (the constraint
// maximum) with values in 1..=1000 from the LCG
// (seed 3512); per case the 1000 values are
// drawn first and then k in 1..=100. Generation
// is inside the timed region. The checksum
// folds in every answer.

fn min_operations(nums: &[i64], k: i64) -> i64 {
    nums.iter().sum::<i64>() % k
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3512;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        let nums: Vec<i64> = (0..1000)
            .map(|_| 1 + next_random(&mut seed) % 1000)
            .collect();
        let k = 1 + next_random(&mut seed) % 100;
        check = (check * 131 + min_operations(&nums, k)) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
