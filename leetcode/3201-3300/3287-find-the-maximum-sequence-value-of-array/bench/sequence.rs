// LeetCode #3287 -- the bench, in Rust, the same as sequence.kara:
// before[i][j][v], some j of the first i values OR to v; after[i][j][v],
// some j of the values from i on do; the answer is the largest v xor w
// over every split i.

fn max_value(nums: &Vec<i64>, k: usize) -> i64 {
    let n = nums.len();
    let empty: Vec<Vec<bool>> = vec![vec![false; 128]; k + 1];
    let mut before: Vec<Vec<Vec<bool>>> = vec![empty.clone(); n + 1];
    let mut after: Vec<Vec<Vec<bool>>> = vec![empty; n + 1];
    before[0][0][0] = true;
    for i in 0..n {
        before[i + 1] = before[i].clone();
        for j in 0..k {
            for v in 0..128 {
                if before[i][j][v] {
                    before[i + 1][j + 1][v | nums[i] as usize] = true;
                }
            }
        }
    }
    after[n][0][0] = true;
    for i in (0..n).rev() {
        after[i] = after[i + 1].clone();
        for j in 0..k {
            for v in 0..128 {
                if after[i + 1][j][v] {
                    after[i][j + 1][v | nums[i] as usize] = true;
                }
            }
        }
    }
    let mut best = 0;
    for i in k..n - k + 1 {
        for v in 0..128 {
            if before[i][k][v] {
                for w in 0..128 {
                    if after[i][k][w] {
                        best = best.max((v ^ w) as i64);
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
    // 6 arrays of 400 values below 2^7, the constraints' most, all drawn
    // before any is answered; asked with k = 200, 175, 150, 125, 100 and
    // 75
    let mut seed = 3287;
    let arrays: Vec<Vec<i64>> = (0..6).map(|_| (0..400).map(|_| next_random(&mut seed) % 128).collect()).collect();
    let ks = [200, 175, 150, 125, 100, 75];
    let mut total = 0i64;
    let mut check = 0i64;
    for a in 0..6 {
        let value = max_value(&arrays[a], ks[a]);
        total += value;
        check = (check * 31 + value) % 1000000007;
    }
    println!("6 arrays of 400 values: value sum {}, checksum {}", total, check);
}
