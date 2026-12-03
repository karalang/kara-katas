// LeetCode #3299 -- the bench, in Rust, the same as consecutive.kara: for
// each direction, how many runs so far end at each value and the sum of
// their values; a new x extends every run ending at x - step and starts
// one of its own, and the single values, runs both ways, are taken off
// once.

const MOD: i64 = 1000000007;

fn get_sum(nums: &[i64]) -> i64 {
    let top = *nums.iter().max().unwrap();
    let mut total = 0i64;
    for step in [1i64, -1] {
        let mut count = vec![0i64; (top + 2) as usize];
        let mut sum = vec![0i64; (top + 2) as usize];
        for &x in nums.iter() {
            let before = (x - step) as usize;
            let runs = (count[before] + 1) % MOD;
            let value = (sum[before] + x * runs) % MOD;
            count[x as usize] = (count[x as usize] + runs) % MOD;
            sum[x as usize] = (sum[x as usize] + value) % MOD;
            total = (total + value) % MOD;
        }
    }
    for &x in nums.iter() {
        total = (total - x % MOD + MOD) % MOD;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 30 arrays of 100000 values, the constraints' most, from 1 to 1000,
    // all drawn before any is answered
    let mut seed = 3299i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..30 {
        cases.push((0..100000).map(|_| 1 + next_random(&mut seed) % 1000).collect());
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for nums in cases.iter() {
        let value = get_sum(nums);
        total += value;
        check = (check * 31 + value) % 1000000007;
    }
    println!("30 arrays of 100000 values: value sum {}, checksum {}", total, check);
}
