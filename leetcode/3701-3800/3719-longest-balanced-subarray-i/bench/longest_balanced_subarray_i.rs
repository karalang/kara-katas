// Bench for LeetCode #3719: the star
// arm on 40 cases generated in the
// loop, each 500 values in 1..100000
// from the LCG seeded 3719 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. The wide
// value range keeps almost every value
// distinct, so the distinct-even minus
// distinct-odd difference walks and
// the early stop cannot fire until
// late; generation is inside the timed
// region for every implementation. The
// sink folds each answer with
// fold(check, ans) = (check * 131 +
// ans) % 1000000007 and prints
// "40 cases: checksum N".
//
use std::collections::HashSet;

fn longest_balanced(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let mut best: i64 = 0;
    for left in 0..n {
        if n - left <= best {
            break;
        }
        let mut seen: HashSet<i64> =
            HashSet::new();
        let mut diff: i64 = 0;
        for right in left..n {
            let x = nums[right as usize];
            if !seen.contains(&x) {
                seen.insert(x);
                if x % 2 == 0 {
                    diff += 1;
                } else {
                    diff -= 1;
                }
            }
            if diff == 0
                    && right - left + 1 > best {
                best = right - left + 1;
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3719;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..500 {
            nums.push(
                1 + next_random(&mut seed)
                    % 100000);
        }
        check = (check * 131
            + longest_balanced(&nums))
            % 1000000007;
    }
    println!("40 cases: checksum {}", check);
}
