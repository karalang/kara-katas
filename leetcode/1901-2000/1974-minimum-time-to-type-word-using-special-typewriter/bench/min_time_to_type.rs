// LeetCode #1974 bench: 100 words of 100 random letters drawn once; then
// 1.5 * 10^6 calls of the ★ arm, each on the word the checksum so far picks.

fn min_time_to_type(word: &str) -> i64 {
    // the pointer turned the shorter way round the circle from each letter
    // to the next, starting at `a`, and one second to type each letter
    let mut at = 'a';
    let mut seconds = 0i64;
    for c in word.chars() {
        let d = (c as i64 - at as i64).abs();
        seconds += d.min(26 - d) + 1;
        at = c;
    }
    seconds
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1974;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..100 {
        let mut w = String::new();
        for _ in 0..100 {
            w.push((b'a' + (next_random(&mut seed) % 26) as u8) as char);
        }
        words.push(w);
    }
    let mut check: i64 = 0;
    for _ in 0..1500000 {
        check = (check * 31 + min_time_to_type(&words[(check % 100) as usize])) % 1000000007;
    }
    println!("1500000 calls: checksum {}", check);
}
