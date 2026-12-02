// LeetCode #3113 bench -- the ★ arm: a strictly falling stack of
// (value, copies); each value pops the smaller ones, joins an equal top
// or starts its own entry, and ends as many subarrays as the top's
// copies.

fn number_of_subarrays(nums: &[i64]) -> i64 {
    let mut stack: Vec<(i64, i64)> = Vec::new();
    let mut count = 0;
    for &x in nums {
        while !stack.is_empty() && stack[stack.len() - 1].0 < x {
            stack.pop();
        }
        if !stack.is_empty() && stack[stack.len() - 1].0 == x {
            let top = stack.len() - 1;
            stack[top].1 += 1;
        } else {
            stack.push((x, 1));
        }
        count += stack[stack.len() - 1].1;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (20, 500000);
    let mut seed = 3113;
    // values from 1 to 1000, so equal values meet often
    let cases: Vec<Vec<i64>> = (0..count).map(|_| (0..n).map(|_| 1 + next_random(&mut seed) % 1000).collect()).collect();
    let mut check = 0;
    for nums in &cases {
        check = (check * 31 + number_of_subarrays(nums)) % 1000000007;
    }
    println!("{} arrays of {} values: checksum {}", count, n, check);
}
