// LeetCode #3337 -- the bench in Rust, the ★ arm, by matrix powers: one
// transformation is a 26 by 26 matrix whose row for a letter has a 1
// under each of the `nums` letters that come after it, round past `z`.
// Its power `t`, by squaring, has for each letter, summed along its row,
// the length one such letter grows to.

const MOD: i64 = 1000000007;

fn multiply(x: &Vec<Vec<i64>>, y: &Vec<Vec<i64>>) -> Vec<Vec<i64>> {
    let mut out: Vec<Vec<i64>> = vec![vec![0; 26]; 26];
    for i in 0..26 {
        for k in 0..26 {
            if x[i][k] != 0 {
                for j in 0..26 {
                    out[i][j] = (out[i][j] + x[i][k] * y[k][j]) % MOD;
                }
            }
        }
    }
    out
}

fn length_after_transformations(s: &String, t: i64, nums: &Vec<i64>) -> i64 {
    let mut step: Vec<Vec<i64>> = vec![vec![0; 26]; 26];
    for c in 0..26 {
        for j in 1..nums[c] as usize + 1 {
            step[c][(c + j) % 26] = 1;
        }
    }
    let mut power: Vec<Vec<i64>> = (0..26).map(|i| (0..26).map(|j| if i == j { 1 } else { 0 }).collect()).collect();
    let mut left = t;
    while left > 0 {
        if left % 2 == 1 {
            power = multiply(&power, &step);
        }
        step = multiply(&step, &step);
        left /= 2;
    }
    let grown: Vec<i64> = power.iter().map(|row| row.iter().fold(0, |sum, &x| (sum + x) % MOD)).collect();
    let mut total = 0;
    for b in s.bytes() {
        total = (total + grown[(b - b'a') as usize]) % MOD;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_word(seed: &mut i64, n: i64) -> String {
    let letters = "abcdefghijklmnopqrstuvwxyz";
    let mut parts: Vec<String> = Vec::new();
    for _ in 0..n {
        let at = (next_random(seed) % 26) as usize;
        parts.push(letters[at..at + 1].to_string());
    }
    parts.join("")
}

fn main() {
    // 56 words of 100000 letters, the constraints' most, each with `nums`
    // from 1 to 25 and 1 to a billion transformations, all drawn before
    // any is answered
    let mut seed: i64 = 3337;
    let mut cases: Vec<(String, i64, Vec<i64>)> = Vec::new();
    for _ in 0..56 {
        let s = random_word(&mut seed, 100000);
        let nums: Vec<i64> = (0..26).map(|_| 1 + next_random(&mut seed) % 25).collect();
        let hi = next_random(&mut seed);
        let t = 1 + (hi * 32768 + next_random(&mut seed)) % 1000000000;
        cases.push((s, t, nums));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (s, t, nums) in &cases {
        let length = length_after_transformations(s, *t, nums);
        total += length;
        check = (check * 31 + length) % 1000000007;
    }
    println!("{} words of 100000 letters: sum {}, checksum {}", cases.len(), total, check);
}
