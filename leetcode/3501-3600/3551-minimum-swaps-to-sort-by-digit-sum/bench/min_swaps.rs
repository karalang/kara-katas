// LeetCode #3551 bench -- Rust: the
// star arm (sort (digit sum, value)
// pairs, map each value to its
// destination index, answer n minus
// the cycle count) on 200 arrays of
// n = 10000 distinct values generated
// in the loop from the LCG (seed
// 3551). Element i starts as
// (i + 1) * 90000 plus a jitter draw
// below 90000 -- disjoint ranges, so
// the values are distinct and below
// 10^9 -- and a Fisher-Yates shuffle
// driven by the same LCG permutes
// them. Generation is inside the
// timed region. The checksum folds
// in every answer as check = (check *
// 131 + got + 1) % 1000000007.

use std::collections::HashMap;

fn digit_sum(mut x: i64) -> i64 {
    let mut total: i64 = 0;
    while x > 0 {
        total += x % 10;
        x /= 10;
    }
    total
}

fn min_swaps(nums: &Vec<i64>) -> i64 {
    let mut pairs: Vec<(i64, i64)> = nums
        .iter()
        .map(|v| (digit_sum(*v), *v))
        .collect();
    pairs.sort();
    let mut dest: HashMap<i64, i64> =
        HashMap::new();
    for i in 0..pairs.len() {
        dest.insert(pairs[i].1, i as i64);
    }
    let mut visited: Vec<bool> =
        vec![false; nums.len()];
    let mut cycles: i64 = 0;
    for i in 0..nums.len() {
        if !visited[i] {
            cycles += 1;
            let mut j = i;
            while !visited[j] {
                visited[j] = true;
                j = dest[&nums[j]] as usize;
            }
        }
    }
    nums.len() as i64 - cycles
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 10000;
    let mut seed: i64 = 3551;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..n {
            nums.push((i + 1) * 90000
                + next_random(&mut seed)
                    % 90000);
        }
        let mut i = n - 1;
        while i >= 1 {
            let j = next_random(&mut seed)
                % (i + 1);
            nums.swap(i as usize, j as usize);
            i -= 1;
        }
        let got = min_swaps(&nums);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
