// LeetCode #2904: Shortest and Lexicographically Smallest Beautiful
// String -- the bench's Rust mirror (see beautiful.kara).

fn shortest_beautiful_substring(s: &str, k: usize) -> String {
    let ones: Vec<usize> = s.char_indices().filter(|&(_, c)| c == '1').map(|(i, _)| i).collect();
    let mut best = String::new();
    if ones.len() >= k {
        for i in 0..ones.len() - k + 1 {
            let span = s[ones[i]..ones[i + k - 1] + 1].to_string();
            if best.is_empty() || span.len() < best.len() || (span.len() == best.len() && span < best) {
                best = span;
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
    let (count, rounds, n) = (100000, 10, 100);
    let mut seed = 2904i64;
    let mut cases: Vec<(String, usize)> = Vec::new();
    for _ in 0..count {
        let chance = next_random(&mut seed) % 100 + 1;
        let s: String = (0..n).map(|_| if next_random(&mut seed) % 100 < chance { '1' } else { '0' }).collect();
        let k = (next_random(&mut seed) % 20 + 1) as usize;
        cases.push((s, k));
    }
    let mut total = 0usize;
    let mut check = 0i64;
    for round in 0..rounds {
        for (s, k) in cases.iter() {
            let got = shortest_beautiful_substring(s, *k);
            total += got.len();
            check = (check * 31 + got.len() as i64 + round) % 1000000007;
        }
    }
    println!("{count} strings of {n}, {rounds} rounds: lengths total {total}, checksum {check}");
}
