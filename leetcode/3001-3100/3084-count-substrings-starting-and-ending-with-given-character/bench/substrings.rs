// LeetCode #3084 bench -- the ★ arm's mirror: count the places holding c,
// then m (m + 1) / 2.

fn count_substrings(s: &[u8], c: u8) -> i64 {
    let m = s.iter().filter(|&&x| x == c).count() as i64;
    m * (m + 1) / 2
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (20usize, 1000000usize, 3usize);
    let letters = b"abcde";
    let mut seed: i64 = 3084;
    let mut cases: Vec<Vec<u8>> = Vec::new();
    for _ in 0..count {
        let s: Vec<u8> = (0..size).map(|_| letters[(next_random(&mut seed) % 5) as usize]).collect();
        cases.push(s);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (i, s) in cases.iter().enumerate() {
            check = (check * 31 + count_substrings(s, letters[(i + round) % 5]) % 1000000007) % 1000000007;
        }
    }
    println!("{} strings of {} letters, {} rounds: checksum {}", count, size, rounds, check);
}
