// LeetCode #3117 bench -- the ★ arm: a memoized search over (place,
// piece, AND so far), the piece either going on or ending where its AND
// meets the target.

use std::collections::HashMap;

fn best(nums: &[i64], targets: &[i64], i: usize, j: usize, so_far: i64, memo: &mut HashMap<(usize, usize, i64), i64>) -> i64 {
    let n = nums.len();
    let m = targets.len();
    if j == m {
        return if i == n { 0 } else { -1 };
    }
    if i == n {
        return -1;
    }
    let key = (i, j, so_far);
    if let Some(&known) = memo.get(&key) {
        return known;
    }
    let here = so_far & nums[i];
    let mut answer = -1;
    if here & targets[j] == targets[j] {
        let go_on = best(nums, targets, i + 1, j, here, memo);
        if go_on != -1 {
            answer = go_on;
        }
        if here == targets[j] {
            let end = best(nums, targets, i + 1, j + 1, -1, memo);
            if end != -1 && (answer == -1 || end + nums[i] < answer) {
                answer = end + nums[i];
            }
        }
    }
    memo.insert(key, answer);
    answer
}

fn minimum_value_sum(nums: &[i64], targets: &[i64]) -> i64 {
    let mut memo = HashMap::new();
    best(nums, targets, 0, 0, -1, &mut memo)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

// a split that exists: m pieces cut at random, each piece's AND the
// target, then the array maybe disturbed at one place
fn planted(n: i64, m: usize, seed: &mut i64) -> (Vec<i64>, Vec<i64>) {
    let mut nums: Vec<i64> = (0..n)
        .map(|_| {
            let low = next_random(seed) % 64;
            1 + low + 64 * (next_random(seed) % 4)
        })
        .collect();
    let mut cuts: Vec<i64> = vec![0];
    while cuts.len() < m {
        let c = 1 + next_random(seed) % (n - 1);
        if !cuts.contains(&c) {
            cuts.push(c);
        }
    }
    cuts.sort();
    cuts.push(n);
    let targets: Vec<i64> = (0..m).map(|p| nums[cuts[p] as usize..cuts[p + 1] as usize].iter().fold(-1, |a, x| a & x)).collect();
    if next_random(seed) % 4 == 0 {
        let at = (next_random(seed) % n) as usize;
        nums[at] = next_random(seed) % 256;
    }
    (nums, targets)
}

fn main() {
    let (count, n, m) = (48, 3000, 10);
    let mut seed = 3117;
    // planted splits, a quarter disturbed at one place
    let cases: Vec<(Vec<i64>, Vec<i64>)> = (0..count).map(|_| planted(n, m, &mut seed)).collect();
    let mut check = 0;
    for (nums, targets) in &cases {
        check = (check * 31 + minimum_value_sum(nums, targets) + 1) % 1000000007;
    }
    println!("{} arrays of {} values in {} pieces: checksum {}", count, n, m, check);
}
