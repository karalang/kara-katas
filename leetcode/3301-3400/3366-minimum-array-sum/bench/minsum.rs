// LeetCode #3366 -- the bench in Rust, the ★ arm: a table of the least sum
// so far for each count of halvings and of subtractions spent, each value
// taking one of five ways.

fn min_array_sum(nums: &Vec<i64>, k: i64, op1: usize, op2: usize) -> i64 {
    let unset = i64::MAX;
    let mut best: Vec<Vec<i64>> = vec![vec![unset; op2 + 1]; op1 + 1];
    best[0][0] = 0;
    for &x in nums.iter() {
        let half = (x + 1) / 2;
        let mut next: Vec<Vec<i64>> = vec![vec![unset; op2 + 1]; op1 + 1];
        for a in 0..op1 + 1 {
            for b in 0..op2 + 1 {
                let here = best[a][b];
                if here == unset {
                    continue;
                }
                next[a][b] = next[a][b].min(here + x);
                if a < op1 {
                    next[a + 1][b] = next[a + 1][b].min(here + half);
                }
                if b < op2 && x >= k {
                    next[a][b + 1] = next[a][b + 1].min(here + x - k);
                }
                if a < op1 && b < op2 {
                    let mut both = unset;
                    if half >= k {
                        both = half - k;
                    }
                    if x >= k {
                        both = both.min((x - k + 1) / 2);
                    }
                    if both != unset {
                        next[a + 1][b + 1] = next[a + 1][b + 1].min(here + both);
                    }
                }
            }
        }
        best = next;
    }
    best.iter().map(|row| *row.iter().min().unwrap()).min().unwrap()
}

// ---- the bench ---------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100 values up to 10^5, the constraints' most, drawn once; then 50
    // rounds, the r-th with k = 1000 + 2000 r, op1 = 100 - r % 30 and
    // op2 = 70 + r % 30
    let mut seed: i64 = 3366;
    let n = 100;
    let nums: Vec<i64> = (0..n).map(|_| (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 100001).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..50usize {
        let got = min_array_sum(&nums, 1000 + 2000 * r as i64, 100 - r % 30, 70 + r % 30);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("50 rounds over 100 values: sum {}, checksum {}", total, check);
}
