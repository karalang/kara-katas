// LeetCode #3031: Minimum Time to Revert Word to Initial State II -- the
// bench twin of time.kara: the prefix function, every border marked by
// following it down, and the first t whose rest after t * k letters is a
// border, or which leaves nothing.
fn minimum_time_to_initial_state(word: &str, k: usize) -> i64 {
    let s: Vec<char> = word.chars().collect();
    let n = s.len();
    let mut pi = vec![0usize; n];
    for i in 1..n {
        let mut j = pi[i - 1];
        while j > 0 && s[i] != s[j] {
            j = pi[j - 1];
        }
        if s[i] == s[j] {
            j += 1;
        }
        pi[i] = j;
    }
    let mut border = vec![false; n + 1];
    let mut b = pi[n - 1];
    while b > 0 {
        border[b] = true;
        b = pi[b - 1];
    }
    let mut t = 1;
    while t * k < n && !border[n - t * k] {
        t += 1;
    }
    t as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (10, 1000000, 3i64);
    let mut seed = 3031;
    let mut cases: Vec<(String, usize)> = Vec::new();
    for _ in 0..count {
        let word: String = (0..n).map(|_| if next_random(&mut seed) % 8 == 0 { 'b' } else { 'a' }).collect();
        let k = (1 + next_random(&mut seed) % 10) as usize;
        cases.push((word, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (word, k) in cases.iter() {
            check = (check * 31 + minimum_time_to_initial_state(word, *k) + round) % 1000000007;
        }
    }
    println!("{} words of {} letters, {} rounds: checksum {}", count, n, rounds, check);
}
