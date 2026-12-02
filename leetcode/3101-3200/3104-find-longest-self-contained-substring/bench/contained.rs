// LeetCode #3104 bench -- the ★ arm's mirror: from each letter's first
// occurrence the substring grows right, its end pushed out to the last
// occurrence of each letter it takes in, dying on a letter seen before
// the start.

fn max_substring_length(s: &str) -> i64 {
    let bytes = s.as_bytes();
    let n = bytes.len() as i64;
    let mut first = vec![-1i64; 26];
    let mut last = vec![-1i64; 26];
    for (i, b) in bytes.iter().enumerate() {
        let c = (b - b'a') as usize;
        if first[c] < 0 {
            first[c] = i as i64;
        }
        last[c] = i as i64;
    }
    let mut best = -1;
    for c in 0..26 {
        let start = first[c];
        if start < 0 {
            continue;
        }
        let mut end = last[c];
        for i in start..n {
            let letter = (bytes[i as usize] - b'a') as usize;
            if first[letter] < start {
                break;
            }
            end = end.max(last[letter]);
            if i == end && end - start + 1 < n {
                best = best.max(end - start + 1);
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
    let (count, size) = (24, 240000);
    let mut seed = 3104;
    let mut cases: Vec<String> = Vec::new();
    for r in 0..count {
        // 12 blocks, block b of the letters 2b and 2b + 1, and string r
        // with a letter of block r % 12 written once more at the end
        let mut s = String::with_capacity(size + 1);
        for b in 0..12 {
            for _ in 0..size / 12 {
                s.push((b'a' + (2 * b + next_random(&mut seed) % 2) as u8) as char);
            }
        }
        s.push((b'a' + (2 * (r % 12)) as u8) as char);
        cases.push(s);
    }
    let mut check = 0;
    for s in cases.iter() {
        check = (check * 31 + max_substring_length(s) + 1) % 1000000007;
    }
    println!("{} strings of {} letters: checksum {}", count, size + 1, check);
}
