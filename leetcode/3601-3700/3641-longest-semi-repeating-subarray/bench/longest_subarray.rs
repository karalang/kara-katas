// Bench for LeetCode #3641: the star arm on
// 20 queries, each at the constraint ceiling
// of n = 100000, generated in the loop from
// the LCG seeded 3641 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continuing across queries.
// Each query first draws k uniform in 20..69,
// then 100000 values uniform in 1..20000,
// inside the constraint range. With about
// fifty repeating values allowed over a
// 20000-value pool the longest window is
// roughly 1200..2000 long, so the left edge
// advances through almost the whole array and
// both map updates and the shrink loop do
// real work on every query. Generation is
// inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + ans) % 1000000007
// and prints "20 cases: checksum N".
//

use std::collections::HashMap;

fn longest_subarray(nums: &[i64], k: i64)
    -> i64
{
    let mut counts: HashMap<i64, i64> =
        HashMap::new();
    let mut left: i64 = 0;
    let mut repeating: i64 = 0;
    let mut ans: i64 = 0;
    for right in 0..nums.len() as i64 {
        let c = counts
            .get(&nums[right as usize])
            .copied()
            .unwrap_or(0)
            + 1;
        counts.insert(nums[right as usize], c);
        if c == 2 {
            repeating += 1;
        }
        while repeating > k {
            let lc = counts
                .get(&nums[left as usize])
                .copied()
                .unwrap_or(0);
            if lc == 2 {
                repeating -= 1;
            }
            counts
                .insert(nums[left as usize], lc - 1);
            left += 1;
        }
        if right - left + 1 > ans {
            ans = right - left + 1;
        }
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3641;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let k = 20 + next_random(&mut state) % 50;
        let mut nums: Vec<i64> =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            nums.push(
                1 + next_random(&mut state)
                    % 20000);
        }
        let got = longest_subarray(&nums, k);
        check = (check * 131 + got)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
