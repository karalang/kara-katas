// LeetCode #1950 bench -- Rust: the star arm (monotonic-stack spans
// plus suffix maximum) on 100 rounds of 50000-number arrays from the
// LCG, values below 1000000, each round's answer folded element by
// element into the checksum.
fn find_maximums(nums: &[i64]) -> Vec<i64> {
    let n = nums.len() as i64;
    let mut prev: Vec<i64> = vec![-1; nums.len()];
    let mut stack: Vec<i64> = Vec::new();
    for i in 0..n {
        while let Some(&top) = stack.last() {
            if nums[top as usize] >= nums[i as usize] {
                stack.pop();
            } else {
                break;
            }
        }
        if let Some(&top) = stack.last() {
            prev[i as usize] = top;
        }
        stack.push(i);
    }
    let mut ans: Vec<i64> = vec![i64::MIN; nums.len()];
    let mut stack: Vec<i64> = Vec::new();
    for i in (0..n).rev() {
        while let Some(&top) = stack.last() {
            if nums[top as usize] > nums[i as usize] {
                stack.pop();
            } else {
                break;
            }
        }
        let next = stack.last().copied().unwrap_or(n);
        let span = next - prev[i as usize] - 1;
        if nums[i as usize] > ans[(span - 1) as usize] {
            ans[(span - 1) as usize] = nums[i as usize];
        }
        stack.push(i);
    }
    let mut i = n - 1;
    while i > 0 {
        i -= 1;
        if ans[(i + 1) as usize] > ans[i as usize] {
            ans[i as usize] = ans[(i + 1) as usize];
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1950;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let nums: Vec<i64> = (0..50000).map(|_| next_random(&mut seed) % 1000000).collect();
        for x in find_maximums(&nums) {
            check = (check * 131 + x + 1) % 1000000007;
        }
    }
    println!("100 rounds of 50000-number arrays: checksum {}", check);
}
