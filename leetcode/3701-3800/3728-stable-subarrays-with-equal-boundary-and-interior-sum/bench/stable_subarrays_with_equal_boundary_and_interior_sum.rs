// Bench for LeetCode #3728: the star
// arm on 5000 cases generated in the
// loop, each a length-200 capacity
// with values -3..3 (draw % 7 - 3),
// from the LCG seeded 3728 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// runs the prefix-sum plus delayed-
// insert hash map count; generation
// is inside the timed region for
// every implementation. The sink
// folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases:
// checksum N".

use std::collections::HashMap;

fn count_stable_subarrays(capacity: &[i64])
        -> i64 {
    let n = capacity.len();
    let mut pref: Vec<i64> = vec![0];
    for i in 0..n {
        pref.push(pref[i] + capacity[i]);
    }
    let mut counts: HashMap<(i64, i64), i64> =
        HashMap::new();
    let mut ans: i64 = 0;
    for r in 0..n {
        if r >= 2 {
            let l = r - 2;
            let key = (capacity[l],
                capacity[l] + pref[l + 1]);
            *counts.entry(key).or_insert(0) += 1;
        }
        ans += counts
            .get(&(capacity[r], pref[r]))
            .copied()
            .unwrap_or(0);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3728;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let mut capacity: Vec<i64> = Vec::new();
        for _t in 0..200 {
            capacity.push(
                next_random(&mut seed) % 7 - 3);
        }
        check = ((check * 131
            + count_stable_subarrays(&capacity))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("5000 cases: checksum {}",
        check);
}
