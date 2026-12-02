// LeetCode #2955: Number of Same-End Substrings -- Rust mirror of
// same.kara (★): prefix counts of every letter, and c * (c + 1) / 2
// same-end substrings for a letter seen c times in the range.

fn same_end_substring_count(s: &str, queries: &[[i64; 2]]) -> Vec<i64> {
    let bytes = s.as_bytes();
    let n = bytes.len();
    let mut before = vec![[0i64; 26]; n + 1];
    for p in 0..n {
        before[p + 1] = before[p];
        before[p + 1][(bytes[p] - b'a') as usize] += 1;
    }
    queries
        .iter()
        .map(|q| {
            let mut count = 0;
            for c in 0..26 {
                let seen = before[q[1] as usize + 1][c] - before[q[0] as usize][c];
                count += seen * (seen + 1) / 2;
            }
            count
        })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (10, 2i64, 30000i64);
    let alphabet = b"abcdefghijklmnopqrstuvwxyz";
    let mut seed = 2955i64;
    let mut cases: Vec<(String, Vec<[i64; 2]>)> = Vec::new();
    for _ in 0..count {
        let text: String = (0..n).map(|_| alphabet[(next_random(&mut seed) % 26) as usize] as char).collect();
        let queries: Vec<[i64; 2]> = (0..n)
            .map(|_| {
                let a = next_random(&mut seed) % n;
                let b = next_random(&mut seed) % n;
                [a.min(b), a.max(b)]
            })
            .collect();
        cases.push((text, queries));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (text, queries) in &cases {
            for x in same_end_substring_count(text, queries) {
                check = (check * 31 + x + round) % 1000000007;
            }
        }
    }
    println!("{count} texts of {n} letters and queries, {rounds} rounds: checksum {check}");
}
