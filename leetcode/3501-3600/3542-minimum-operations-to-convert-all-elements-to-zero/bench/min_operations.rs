// LeetCode #3542 bench -- Rust: the star arm
// (one pass with a monotonic increasing
// stack) on 4000 arrays of length 2000
// generated in the loop from the LCG (seed
// 3542): each step advances seed = (seed *
// 1103515245 + 12345) % 2147483648 and takes
// the value seed % 100001, covering the full
// constraint range 0..=100000. Generation is
// inside the timed region. The checksum
// folds in every answer as check = (check *
// 131 + got) % 1000000007.

fn min_operations(nums: &[i64]) -> i64 {
    let mut stack: Vec<i64> = Vec::new();
    let mut ops: i64 = 0;
    for &x in nums {
        if x == 0 {
            stack.clear();
            continue;
        }
        while let Some(&top) = stack.last() {
            if top > x {
                stack.pop();
            } else {
                break;
            }
        }
        if stack.is_empty() || stack[stack.len() - 1] < x {
            stack.push(x);
            ops += 1;
        }
    }
    ops
}

fn main() {
    let mut seed: i64 = 3542;
    let mut check: i64 = 0;
    for _ in 0..4000 {
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..2000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            nums.push(seed % 100001);
        }
        check = (check * 131 + min_operations(&nums)) % 1000000007;
    }
    println!("4000 random cases: checksum {}", check);
}
