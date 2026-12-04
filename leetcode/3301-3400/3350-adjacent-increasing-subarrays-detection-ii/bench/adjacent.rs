// LeetCode #3350 -- the bench in Rust, the ★ arm: the run so far and the
// run before it, each run offering `run / 2` and `min(previous, run)`.

fn max_increasing_subarrays(nums: &Vec<i64>) -> i64 {
    let mut best = 0;
    let mut previous = 0;
    let mut current = 1;
    for i in 1..nums.len() {
        if nums[i] > nums[i - 1] {
            current += 1;
        } else {
            previous = current;
            current = 1;
        }
        best = best.max((current / 2).max(previous.min(current)));
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 48 arrays of 200000 values, the constraints' most, all drawn before
    // any is answered: each a walk that falls 1 time in 2 to 2^13
    let mut seed: i64 = 3350;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for a in 0..48 {
        let fall = 2i64.pow(1 + a % 13);
        let mut nums: Vec<i64> = vec![next_random(&mut seed) % 1000];
        for i in 1..200000 {
            let r = next_random(&mut seed);
            let step = if r % fall == 0 { -(r % 50) } else { 1 + r % 50 };
            nums.push(nums[i - 1] + step);
        }
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for nums in &arrays {
        let k = max_increasing_subarrays(nums);
        total += k;
        check = (check * 31 + k) % 1000000007;
    }
    println!("{} arrays of 200000 values: sum {}, checksum {}", arrays.len(), total, check);
}
