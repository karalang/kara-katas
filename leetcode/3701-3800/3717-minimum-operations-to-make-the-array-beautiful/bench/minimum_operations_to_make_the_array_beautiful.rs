// Bench for LeetCode #3717: the star
// arm on 300 cases generated in the
// loop, each an array of length 100
// with values in 1..50 from the LCG
// seeded 3717 (state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536), continuing
// across cases. Each case runs the
// sparse DP over reachable ending
// values; generation is inside the
// timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "300 cases: checksum N".
//

fn min_operations(nums: &[i64]) -> i64 {
    let n = nums.len();
    if n <= 1 {
        return 0;
    }
    let mut top: i64 = 0;
    for i in 0..n {
        if nums[i] > top {
            top = nums[i];
        }
    }
    let cap = 2 * top;
    let mut vals: Vec<i64> = vec![nums[0]];
    let mut costs: Vec<i64> = vec![0];
    for i in 1..n {
        let x = nums[i];
        let mut next_vals: Vec<i64> = Vec::new();
        let mut next_costs: Vec<i64> = Vec::new();
        for s in 0..vals.len() {
            let pre = vals[s];
            let mut cur =
                (x + pre - 1) / pre * pre;
            while cur <= cap {
                let cost = costs[s] + cur - x;
                let mut at: i64 = -1;
                for t in 0..next_vals.len() {
                    if next_vals[t] == cur {
                        at = t as i64;
                    }
                }
                if at < 0 {
                    next_vals.push(cur);
                    next_costs.push(cost);
                } else if cost
                        < next_costs[at as usize] {
                    next_costs[at as usize] = cost;
                }
                cur += pre;
            }
        }
        vals = next_vals;
        costs = next_costs;
    }
    let mut best = costs[0];
    for s in 1..costs.len() {
        if costs[s] < best {
            best = costs[s];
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
    let mut seed: i64 = 3717;
    let mut check: i64 = 0;
    for _case in 0..300 {
        let mut a: Vec<i64> = Vec::new();
        for _t in 0..100 {
            a.push(1 + next_random(&mut seed) % 50);
        }
        check = (check * 131
            + min_operations(&a)) % 1000000007;
    }
    println!("300 cases: checksum {}", check);
}
