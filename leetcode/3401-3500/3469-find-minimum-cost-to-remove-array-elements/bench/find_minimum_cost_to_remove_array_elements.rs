// LeetCode #3469 bench -- Rust: the star arm
// (bottom-up DP over the (first, i) state with two
// rolling rows) on 40 random arrays of n = 1000 from
// the LCG, values in 1..1000000 -- n at the constraint
// maximum, so each case runs about n^2/4 DP states.
// The checksum folds in each answer.

fn min_cost(nums: &[i64]) -> i64 {
    let n = nums.len();
    if n <= 2 {
        return nums.iter().copied().max().unwrap_or(0);
    }
    let mut dp_next = vec![0i64; n];
    let top = if n % 2 == 1 {
        for first in 0..n {
            dp_next[first] = nums[first];
        }
        n - 2
    } else {
        for first in 0..n - 1 {
            dp_next[first] = nums[first].max(nums[n - 1]);
        }
        n - 3
    };
    let mut i = top;
    loop {
        let mut dp_cur = vec![0i64; n];
        for first in 0..i {
            let a = nums[first];
            let b = nums[i];
            let c = nums[i + 1];
            let cand1 = a.max(b) + dp_next[i + 1];
            let cand2 = a.max(c) + dp_next[i];
            let cand3 = b.max(c) + dp_next[first];
            dp_cur[first] = cand1.min(cand2).min(cand3);
        }
        dp_next = dp_cur;
        if i == 1 {
            break;
        }
        i -= 2;
    }
    dp_next[0]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3469;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..1000 {
            nums.push(1 + next_random(&mut seed) % 1000000);
        }
        check = (check * 131 + min_cost(&nums)) % 1000000007;
    }
    println!("40 random cases: checksum {}", check);
}
