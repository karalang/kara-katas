// LeetCode #3538 bench -- Rust: the
// star arm (iterative DP over kept
// signs, flat dp[a][sz][used] table)
// on 2000 pre-generated cases of
// n = 50, k = 10. Each case is drawn
// from the LCG (seed 3538): 49 gaps in
// 1..=2000, then 50 times in 1..=2
// (so sum(time) <= 100). All 2000
// cases are generated first, then
// solved; generation is inside the
// timed region. The checksum folds in
// every answer as
// check = (check * 131 + ans) % 1000000007.

fn min_travel_time(
    _l: i64,
    n: i64,
    k: i64,
    position: &[i64],
    time: &[i64],
) -> i64 {
    let inf: i64 = 1000000000000;
    let mut pref = vec![0i64; (n + 1) as usize];
    for i in 0..n as usize {
        pref[i + 1] = pref[i] + time[i];
    }
    let w = (k + 1) as usize;
    let mut dp = vec![inf; n as usize * w * w];
    dp[0] = 0;
    for a in 0..(n - 1) as usize {
        let sz_max = std::cmp::min(a, k as usize);
        for sz in 0..=sz_max {
            let rate = pref[a + 1] - pref[a - sz];
            for used in sz..=k as usize {
                let cur = dp[(a * w + sz) * w + used];
                if cur != inf {
                    let b_max = std::cmp::min(
                        n as usize,
                        a + 2 + (k as usize - used),
                    );
                    for b in a + 1..b_max {
                        let gap = b - a - 1;
                        let idx =
                            (b * w + gap) * w + used + gap;
                        let value = cur
                            + rate * (position[b] - position[a]);
                        if value < dp[idx] {
                            dp[idx] = value;
                        }
                    }
                }
            }
        }
    }
    let mut ans = inf;
    for sz in 0..=k as usize {
        let value =
            dp[(((n - 1) as usize) * w + sz) * w + k as usize];
        if value < ans {
            ans = value;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn make_case(
    seed: &mut i64,
    n: i64,
    gap_mod: i64,
    time_mod: i64,
) -> (Vec<i64>, Vec<i64>) {
    let mut position: Vec<i64> = vec![0];
    for _sign in 1..n {
        let gap = 1 + next_random(seed) % gap_mod;
        position.push(position[position.len() - 1] + gap);
    }
    let mut time: Vec<i64> = Vec::new();
    for _sign in 0..n {
        time.push(1 + next_random(seed) % time_mod);
    }
    (position, time)
}

fn main() {
    let mut seed: i64 = 3538;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _case in 0..2000 {
        cases.push(make_case(&mut seed, 50, 2000, 2));
    }
    let mut check: i64 = 0;
    for (position, time) in &cases {
        let ans = min_travel_time(
            position[49], 50, 10, position, time,
        );
        check = (check * 131 + ans) % 1000000007;
    }
    println!("2000 cases: checksum {}", check);
}
