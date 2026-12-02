// LeetCode #3090 bench -- the ★ arm's mirror: a sliding window with
// counts in `[0; 26]`, shrunk while the new letter has three copies.

fn maximum_length_substring(s: &[u8]) -> i64 {
    let mut counts = [0i64; 26];
    let mut left = 0usize;
    let mut best = 0i64;
    for right in 0..s.len() {
        let c = (s[right] - b'a') as usize;
        counts[c] += 1;
        while counts[c] > 2 {
            counts[(s[left] - b'a') as usize] -= 1;
            left += 1;
        }
        best = best.max((right - left + 1) as i64);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (12usize, 1000000usize);
    let letters = b"abcdefghijklmnopqrstuvwxyz";
    let mut seed: i64 = 3090;
    let mut cases: Vec<Vec<u8>> = Vec::new();
    for i in 0..count {
        // the alphabet's size grows with the string: 4 letters up to 26
        let size_of = (4 + 2 * i) as i64;
        let s: Vec<u8> = (0..size).map(|_| letters[(next_random(&mut seed) % size_of) as usize]).collect();
        cases.push(s);
    }
    let mut check: i64 = 0;
    for s in cases.iter() {
        check = (check * 31 + maximum_length_substring(s)) % 1000000007;
    }
    println!("{} strings of {} letters: checksum {}", count, size, check);
}
