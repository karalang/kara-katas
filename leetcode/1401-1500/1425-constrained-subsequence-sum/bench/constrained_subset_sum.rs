use std::collections::VecDeque;

fn constrained_subset_sum(nums: &[i32], k: i32) -> i32 {
    let k = k as i64;
    let mut best: Vec<i32> = vec![0; nums.len()];
    let mut window: VecDeque<i64> = VecDeque::new();
    let mut answer = i32::MIN;
    for i in 0..nums.len() as i64 {
        if window.front().cloned() == Some(i - k - 1) {
            window.pop_front();
        }
        let before = match window.front() {
            Some(&j) => best[j as usize].max(0),
            None => 0,
        };
        best[i as usize] = nums[i as usize] + before;
        answer = answer.max(best[i as usize]);
        while window.back().is_some_and(|&j| best[j as usize] <= best[i as usize]) {
            window.pop_back();
        }
        window.push_back(i);
    }
    answer
}

fn main() {
    let mut seed: i64 = 1425;
    let mut pool: Vec<i32> = Vec::with_capacity(1000000);
    for _ in 0..1000000 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        pool.push((seed / 65536 % 20001 - 10000) as i32);
    }
    let mut check: i64 = 0;
    for _ in 0..500 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let start = (seed / 65536 % 900001) as usize;
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let k = (1 + seed / 65536 % 1000) as i32;
        check = (check * 131 + constrained_subset_sum(&pool[start..start + 100000], k) as i64) % 1000000007;
    }
    println!("500 windows of 10^5 numbers: checksum {}", check);
}
