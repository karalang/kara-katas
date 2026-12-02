// LeetCode #3144 -- the ★ arm in Rust: the fewest pieces for each
// prefix, the last piece grown leftwards with its counts, largest count
// and distinct letters kept; it is balanced exactly when the largest
// count times the distinct letters is its length.

fn minimum_substrings_in_partition(s: &[u8]) -> i64 {
    let n = s.len();
    let mut fewest: Vec<i64> = vec![n as i64; n + 1];
    fewest[0] = 0;
    for end in 1..=n {
        let mut counts = [0i64; 26];
        let mut largest = 0i64;
        let mut distinct = 0i64;
        let mut start = end;
        while start > 0 {
            start -= 1;
            let letter = (s[start] - b'a') as usize;
            if counts[letter] == 0 {
                distinct += 1;
            }
            counts[letter] += 1;
            largest = largest.max(counts[letter]);
            if largest * distinct == (end - start) as i64 {
                fewest[end] = fewest[end].min(fewest[start] + 1);
            }
        }
    }
    fewest[n]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3144i64;
    let mut texts: Vec<Vec<u8>> = Vec::new();
    for letters in 1..=10i64 {
        let s: Vec<u8> = (0..1000).map(|_| b'a' + (next_random(&mut seed) % letters) as u8).collect();
        texts.push(s);
    }
    let mut check = 0i64;
    for _ in 0..5 {
        for s in texts.iter() {
            check = (check * 31 + minimum_substrings_in_partition(s)) % 1000000007;
        }
    }
    println!("10 strings of 1000 letters, 5 rounds: checksum {check}");
}
