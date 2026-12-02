// LeetCode #3146 -- the ★ arm in Rust: each letter's place in s noted
// in an array of 26, then t walked once, summing how far each letter
// moved.

fn find_permutation_difference(s: &[u8], t: &[u8]) -> i64 {
    let mut place = [0i64; 26];
    for (i, &b) in s.iter().enumerate() {
        place[(b - b'a') as usize] = i as i64;
    }
    let mut total = 0i64;
    for (j, &b) in t.iter().enumerate() {
        total += (place[(b - b'a') as usize] - j as i64).abs();
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shuffled(letters: &[u8], seed: &mut i64) -> Vec<u8> {
    let mut out = letters.to_vec();
    let mut i = out.len();
    while i > 1 {
        let j = (next_random(seed) % i as i64) as usize;
        i -= 1;
        out.swap(i, j);
    }
    out
}

fn main() {
    let all: Vec<u8> = (0..26).map(|i| b'a' + i as u8).collect();
    let mut seed = 3146i64;
    let mut pairs: Vec<(Vec<u8>, Vec<u8>)> = Vec::new();
    for _ in 0..10000 {
        let s = shuffled(&all, &mut seed);
        let t = shuffled(&all, &mut seed);
        pairs.push((s, t));
    }
    let mut check = 0i64;
    for _ in 0..100 {
        for (s, t) in pairs.iter() {
            check = (check * 31 + find_permutation_difference(s, t)) % 1000000007;
        }
    }
    println!("10000 pairs of 26 letters, 100 rounds: checksum {check}");
}
