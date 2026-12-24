// LeetCode #3445 bench -- Rust: the star arm
// (20 ordered digit pairs, one sliding-left-edge
// scan per pair with a four-entry parity table of
// minimum prefix differences) on 12 random cases
// from the LCG: length 18000..22000 over digits
// '0'..'4', k in 100..5099. The checksum folds in
// each case's answer. Generation is inside the
// timed region.

const INF: i64 = 1000000000;

fn max_difference(digits: &[i64], k: i64) -> i64 {
    let n = digits.len() as i64;
    let mut best = -INF;
    for a in 0..5 {
        for b in 0..5 {
            if a == b {
                continue;
            }
            let mut cur_a: i64 = 0;
            let mut cur_b: i64 = 0;
            let mut pre_a: i64 = 0;
            let mut pre_b: i64 = 0;
            let mut left: i64 = -1;
            let mut table: [i64; 4] = [INF; 4];
            for r in 0..n {
                let d = digits[r as usize];
                if d == a {
                    cur_a += 1;
                }
                if d == b {
                    cur_b += 1;
                }
                while r - left >= k && cur_b - pre_b >= 2 {
                    let idx = ((pre_a % 2) * 2 + pre_b % 2) as usize;
                    if pre_a - pre_b < table[idx] {
                        table[idx] = pre_a - pre_b;
                    }
                    left += 1;
                    let ld = digits[left as usize];
                    if ld == a {
                        pre_a += 1;
                    }
                    if ld == b {
                        pre_b += 1;
                    }
                }
                let want = (((cur_a % 2) ^ 1) * 2 + cur_b % 2) as usize;
                if table[want] < INF {
                    let cand = cur_a - cur_b - table[want];
                    if cand > best {
                        best = cand;
                    }
                }
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3445;
    let mut check: i64 = 0;
    for _case in 0..12 {
        let n = 18000 + next_random(&mut seed) % 4001;
        let k = 100 + next_random(&mut seed) % 5000;
        let mut digits: Vec<i64> = Vec::new();
        for _i in 0..n {
            digits.push(next_random(&mut seed) % 5);
        }
        let got = max_difference(&digits, k);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    println!("12 queries: checksum {}", check);
}
