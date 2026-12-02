// LeetCode #1856: Maximum Subarray Min-Product -- the bench in Rust: the ★
// arm over 100 calls on 20 lists of 10^5 numbers up to 10^7, built once,
// each call's list drawn from the checksum so far. Each call is handed a
// slice of the list, not a copy.

fn max_sum_min_product(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut prefix = vec![0i64; n + 1];
    for i in 0..n {
        prefix[i + 1] = prefix[i] + nums[i];
    }
    let mut left = vec![-1i64; n];
    let mut right = vec![n as i64; n];
    let mut stack: Vec<usize> = Vec::new();
    for i in 0..n {
        while !stack.is_empty() && nums[*stack.last().unwrap()] >= nums[i] {
            stack.pop();
        }
        if let Some(&top) = stack.last() {
            left[i] = top as i64;
        }
        stack.push(i);
    }
    stack.clear();
    for i in (0..n).rev() {
        while !stack.is_empty() && nums[*stack.last().unwrap()] >= nums[i] {
            stack.pop();
        }
        if let Some(&top) = stack.last() {
            right[i] = top as i64;
        }
        stack.push(i);
    }
    let mut best = 0;
    for i in 0..n {
        best = best.max(nums[i] * (prefix[right[i] as usize] - prefix[(left[i] + 1) as usize]));
    }
    best % 1000000007
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide_random(seed: &mut i64) -> i64 {
    let high = next_random(seed);
    high * 32768 + next_random(seed)
}

fn main() {
    let mut seed = 1856;
    let lists: Vec<Vec<i64>> = (0..20)
        .map(|_| (0..100000).map(|_| 1 + wide_random(&mut seed) % 10000000).collect())
        .collect();
    let mut check: i64 = 0;
    for call in 0..100i64 {
        check = (check * 31 + max_sum_min_product(&lists[((check * 7 + call) % 20) as usize])) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
