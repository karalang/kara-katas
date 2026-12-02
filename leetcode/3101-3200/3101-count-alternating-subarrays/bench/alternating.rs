// LeetCode #3101 bench -- the ★ arm's mirror: a running alternating run
// length, reset to 1 wherever two neighbours match, added up.

fn count_alternating_subarrays(nums: &[i64]) -> i64 {
    let mut run = 0;
    let mut total = 0;
    for i in 0..nums.len() {
        if i > 0 && nums[i] != nums[i - 1] {
            run += 1;
        } else {
            run = 1;
        }
        total += run;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (16, 1000000);
    let mut seed = 3101;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for r in 0..count {
        // each value flipped from the last with chance (90 + r) in 100
        let mut nums: Vec<i64> = vec![0];
        for _ in 1..size {
            let last = nums[nums.len() - 1];
            nums.push(if next_random(&mut seed) % 100 < 90 + r { 1 - last } else { last });
        }
        cases.push(nums);
    }
    let mut check = 0;
    for nums in cases.iter() {
        check = (check * 31 + count_alternating_subarrays(nums)) % 1000000007;
    }
    println!("{} arrays of {} values: checksum {}", count, size, check);
}
