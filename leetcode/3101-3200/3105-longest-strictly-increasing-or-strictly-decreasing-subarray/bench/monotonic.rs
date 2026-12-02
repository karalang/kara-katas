// LeetCode #3105 bench -- the ★ arm's mirror: one pass keeping the
// lengths of the strictly rising and strictly falling runs ending at
// each value.

fn longest_monotonic_subarray(nums: &[i64]) -> i64 {
    let mut rising = 1;
    let mut falling = 1;
    let mut best = 1;
    for i in 1..nums.len() {
        if nums[i] > nums[i - 1] {
            rising += 1;
            falling = 1;
        } else if nums[i] < nums[i - 1] {
            falling += 1;
            rising = 1;
        } else {
            rising = 1;
            falling = 1;
        }
        best = best.max(rising).max(falling);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (12, 1000000);
    let mut seed = 3105;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for r in 0..count {
        // a walk that steps up with chance (50 + r) in 100, else down,
        // level one time in 20
        let mut nums: Vec<i64> = vec![0];
        for _ in 1..size {
            let roll = next_random(&mut seed) % 100;
            let step = if roll < 5 { 0 } else if roll < 55 + r { 1 } else { -1 };
            nums.push(nums[nums.len() - 1] + step);
        }
        cases.push(nums);
    }
    let mut check = 0;
    for nums in cases.iter() {
        check = (check * 31 + longest_monotonic_subarray(nums)) % 1000000007;
    }
    println!("{} walks of {} values: checksum {}", count, size, check);
}
