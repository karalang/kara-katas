// Bench for LeetCode #3659: the star
// arm on 120 cases generated in the
// loop. Each case has n = 25000 values
// drawn from the LCG seeded 3659 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case sets k to 500 or 1000
// by its parity, so the group count is
// 50 or 25; each value is then
// 1 + draw % 1000, so a thousand values
// occur about 25 times each and the
// largest frequency lands near 40:
// at k = 500 the answer is true, at
// k = 1000 false, 57 of the 120 true,
// and either way every element is
// counted before the largest frequency
// is compared, so no case exits early.
// The work is the per-element hash-map
// count, on top of the same generation
// loop every implementation runs.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer's bit as check =
// (check * 131 + bit) % 1000000007 and
// prints "120 cases: checksum N".

use std::collections::HashMap;

fn partition_array(nums: &[i64], k: i64) -> bool {
    let n = nums.len() as i64;
    if k < 1 || n == 0 || n % k != 0 {
        return false;
    }
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for &x in nums {
        *counts.entry(x).or_insert(0) += 1;
    }
    counts.values().max().copied().unwrap_or(0) <= n / k
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3659;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let k = if next_random(&mut state) % 2 == 0 {
            500
        } else {
            1000
        };
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..25000 {
            nums.push(
                1 + next_random(&mut state) % 1000);
        }
        let ans = partition_array(&nums, k);
        let bit = if ans { 1 } else { 0 };
        check = (check * 131 + bit) % 1000000007;
    }
    println!("120 cases: checksum {}", check);
}
