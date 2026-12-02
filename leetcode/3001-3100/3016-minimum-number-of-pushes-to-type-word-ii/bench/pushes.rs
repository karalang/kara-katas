// LeetCode #3016: Minimum Number of Pushes to Type Word II -- the bench
// twin of pushes.kara: each letter's count, sorted largest first, the
// i-th costing i / 8 + 1 pushes a time.
fn minimum_pushes(word: &str) -> i64 {
    let mut counts = vec![0i64; 26];
    for b in word.bytes() {
        counts[(b - b'a') as usize] += 1;
    }
    counts.sort_by(|a, b| b.cmp(a));
    counts.iter().enumerate().map(|(i, &c)| (i as i64 / 8 + 1) * c).sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (100, 100000, 3i64);
    let alphabet: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut seed = 3016;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..count {
        words.push((0..n).map(|_| { let a = next_random(&mut seed) % 26; let b = next_random(&mut seed) % 26; alphabet[a.min(b) as usize] }).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for word in words.iter() {
            check = (check * 31 + minimum_pushes(word) + round) % 1000000007;
        }
    }
    println!("{} words of {} letters, {} rounds: checksum {}", count, n, rounds, check);
}
