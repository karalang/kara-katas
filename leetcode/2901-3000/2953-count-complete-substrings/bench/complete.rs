// LeetCode #2953: Count Complete Substrings -- Rust mirror of
// complete.kara (★): the word cut into runs of near neighbours, then a
// window of m * k letters slid along each run for every m, with a tally
// of the letters at exactly k.

fn count_complete_substrings(word: &str, k: i64) -> i64 {
    let s = word.as_bytes();
    let n = s.len();
    let mut total = 0i64;
    let mut start = 0usize;
    while start < n {
        let mut end = start + 1;
        while end < n && (s[end] as i64 - s[end - 1] as i64).abs() <= 2 {
            end += 1;
        }
        for m in 1..27i64 {
            let size = (m * k) as usize;
            if size > end - start {
                break;
            }
            let mut counts = [0i64; 26];
            let mut exact = 0i64;
            for p in start..end {
                let c = (s[p] - b'a') as usize;
                counts[c] += 1;
                if counts[c] == k {
                    exact += 1;
                } else if counts[c] == k + 1 {
                    exact -= 1;
                }
                if p - start >= size {
                    let d = (s[p - size] - b'a') as usize;
                    if counts[d] == k {
                        exact -= 1;
                    } else if counts[d] == k + 1 {
                        exact += 1;
                    }
                    counts[d] -= 1;
                }
                if p - start + 1 >= size && exact == m {
                    total += 1;
                }
            }
        }
        start = end;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (400, 3i64);
    let alphabet = b"abcde";
    let mut seed = 2953i64;
    let mut cases: Vec<(String, i64)> = Vec::new();
    for _ in 0..count {
        let word: String = (0..10000).map(|_| alphabet[(next_random(&mut seed) % 5) as usize] as char).collect();
        let k = 1 + next_random(&mut seed) % 4;
        cases.push((word, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (word, k) in &cases {
            check = (check * 31 + count_complete_substrings(word, *k) + round) % 1000000007;
        }
    }
    println!("{count} words of 10000 letters, {rounds} rounds: checksum {check}");
}
