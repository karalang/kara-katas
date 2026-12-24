// LeetCode #3441 bench -- Rust: the star arm (suffix
// DP over position, last letter and run capped at 3,
// then greedy reconstruction) on 60 random captions
// from the LCG, each 3000..5000 letters over the full
// alphabet. The checksum folds in each answer
// character by character. Generation is inside the
// timed region.

fn minimum_cost_good_caption(caption: &[u8]) -> Vec<u8> {
    let n = caption.len();
    if n < 3 {
        return Vec::new();
    }
    let a: Vec<i64> = caption.iter().map(|b| (b - 97) as i64).collect();
    let inf: i64 = 1000000000;
    let mut dp: Vec<i64> = vec![inf; (n + 1) * 78];
    for c in 0..26 {
        dp[n * 78 + 52 + c] = 0;
    }
    for pos in (0..n).rev() {
        let av = a[pos];
        let mut best1 = inf * 2;
        let mut best2 = inf * 2;
        let mut argbest: i64 = -1;
        for c in 0..26i64 {
            let v = (c - av).abs() + dp[(pos + 1) * 78 + c as usize];
            if v < best1 {
                best2 = best1;
                best1 = v;
                argbest = c;
            } else if v < best2 {
                best2 = v;
            }
        }
        for c in 0..26i64 {
            let stay = (c - av).abs();
            let cu = c as usize;
            dp[pos * 78 + cu] = stay + dp[(pos + 1) * 78 + 26 + cu];
            dp[pos * 78 + 26 + cu] = stay + dp[(pos + 1) * 78 + 52 + cu];
            let switch = if c == argbest { best2 } else { best1 };
            dp[pos * 78 + 52 + cu] = (stay + dp[(pos + 1) * 78 + 52 + cu]).min(switch);
        }
    }
    let mut budget = inf * 2;
    for c in 0..26i64 {
        budget = budget.min((c - a[0]).abs() + dp[78 + c as usize]);
    }
    let mut out: Vec<u8> = Vec::new();
    let mut prev: i64 = 26;
    let mut run: i64 = 0;
    for pos in 0..n {
        for c in 0..26i64 {
            if prev != 26 && c != prev && run < 3 {
                continue;
            }
            let next_cost = if c == prev {
                dp[(pos + 1) * 78 + (if run == 1 { 26 } else { 52 }) + c as usize]
            } else {
                dp[(pos + 1) * 78 + c as usize]
            };
            if (c - a[pos]).abs() + next_cost == budget {
                out.push(b'a' + c as u8);
                budget = next_cost;
                run = if c == prev { (run + 1).min(3) } else { 1 };
                prev = c;
                break;
            }
        }
    }
    out
}

fn fold_answer(check: i64, ans: &[u8]) -> i64 {
    if ans.is_empty() {
        return check * 131 % 1000000007;
    }
    let mut out = check;
    for b in ans {
        out = (out * 131 + (*b as i64) - 96) % 1000000007;
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3441;
    let mut check: i64 = 0;
    for _case in 0..60 {
        let n = 3000 + next_random(&mut seed) % 2001;
        let s: Vec<u8> = (0..n)
            .map(|_| b'a' + (next_random(&mut seed) % 26) as u8)
            .collect();
        check = fold_answer(check, &minimum_cost_good_caption(&s));
    }
    println!("60 queries: checksum {}", check);
}
