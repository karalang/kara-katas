// LeetCode #3472 bench -- Rust: the star arm
// (minimum operations for every length in every
// interval, three rolling flat layers) on 16 random
// strings of n = 200 (the constraint maximum) from
// the LCG, letters in a..z, at k = 100 -- below the
// 13 * 100 = 1300 saturation point, so no call takes
// the whole-string shortcut and every call sweeps
// the full interval-by-length table. The checksum
// folds in each answer.

fn longest_palindromic_subsequence(s: &[u8], k: i64) -> i64 {
    let codes: Vec<i64> = s.iter().map(|b| (b - b'a') as i64).collect();
    let n = codes.len() as i64;
    if n <= 1 {
        return n;
    }
    if k >= 13 * (n / 2) {
        return n;
    }
    let width = (n + 1) as usize;
    let inf: i64 = 1000000000;
    let mut prev2 = vec![inf; (n as usize) * width];
    let mut prev1 = vec![inf; (n as usize) * width];
    for i in 0..n as usize {
        prev2[i * width] = 0;
        prev1[i * width] = 0;
        prev1[i * width + 1] = 0;
    }
    for length in 2..=n {
        let mut cur = vec![inf; (n as usize) * width];
        for i in 0..=(n - length) {
            let j = i + length - 1;
            let d = (codes[i as usize] - codes[j as usize]).abs();
            let pair = d.min(26 - d);
            let row = i as usize * width;
            cur[row] = 0;
            cur[row + 1] = 0;
            for l in 2..=length {
                let l = l as usize;
                let mut best = prev1[row + l].min(prev1[row + width + l]);
                best = best.min(prev2[row + width + l - 2] + pair);
                cur[row + l] = best;
            }
        }
        prev2 = prev1;
        prev1 = cur;
    }
    let mut ans = 0;
    for l in 0..=n {
        if prev1[l as usize] <= k {
            ans = l;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3472;
    let mut check: i64 = 0;
    for _c in 0..16 {
        let mut s: Vec<u8> = Vec::new();
        for _i in 0..200 {
            s.push(b'a' + (next_random(&mut seed) % 26) as u8);
        }
        check = (check * 131 + longest_palindromic_subsequence(&s, 100))
            % 1000000007;
    }
    println!("16 random cases: checksum {}", check);
}
