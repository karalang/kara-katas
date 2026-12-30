// Bench for LeetCode #3712: the star arm
// on 2000 cases generated in the loop, each
// 2000 values uniform in 1..100 and a k in
// 1..10 drawn after the values, from the
// LCG seeded 3712 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536), continuing across cases.
// Each case counts frequencies in a hash
// map and sums value * freq over
// frequencies divisible by k; generation
// is inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "2000 cases: checksum N".
//

use std::collections::HashMap;

fn sum_divisible_by_k(nums: &[i64],
        k: i64) -> i64 {
    if k <= 0 {
        return 0;
    }
    let mut counts: HashMap<i64, i64> =
        HashMap::new();
    for x in nums.iter() {
        *counts.entry(*x).or_insert(0) += 1;
    }
    let mut ans: i64 = 0;
    for (value, freq) in counts.iter() {
        if freq % k == 0 {
            ans += value * freq;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3712;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..2000 {
            nums.push(1 + next_random(&mut seed)
                % 100);
        }
        let k = 1 + next_random(&mut seed) % 10;
        check = (check * 131
            + sum_divisible_by_k(&nums, k))
            % 1000000007;
    }
    println!("2000 cases: checksum {}", check);
}
