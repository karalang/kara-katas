// LeetCode #3135 -- the ★ arm in Rust: n + m - 2 L, L the longest common
// substring from the run DP, one row walked right to left.

fn min_operations(initial: &str, target: &str) -> i64 {
    let a = initial.as_bytes();
    let b = target.as_bytes();
    let (n, m) = (a.len(), b.len());
    let mut run = vec![0i64; m + 1];
    let mut longest = 0;
    for i in 1..=n {
        for j in (1..=m).rev() {
            run[j] = if a[i - 1] == b[j - 1] { run[j - 1] + 1 } else { 0 };
            longest = longest.max(run[j]);
        }
    }
    (n + m) as i64 - 2 * longest
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn word(n: usize, letters: i64, seed: &mut i64) -> String {
    (0..n).map(|_| (97 + next_random(seed) % letters) as u8 as char).collect()
}

fn main() {
    let mut seed = 3135i64;
    let pairs: Vec<(String, String)> = (0..10)
        .map(|p| {
            let letters = 2 + 2 * p;
            let initial = word(1000, letters, &mut seed);
            let target = word(1000, letters, &mut seed);
            (initial, target)
        })
        .collect();
    let mut check = 0i64;
    for _ in 0..5 {
        for (initial, target) in pairs.iter() {
            check = (check * 31 + min_operations(initial, target)) % 1000000007;
        }
    }
    println!("10 pairs of 1000 letters, 5 rounds: checksum {check}");
}
