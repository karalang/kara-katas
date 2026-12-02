// LeetCode #3138 -- the ★ arm in Rust: the divisors of n tried from the
// smallest, every block's letter counts compared with the first block's.

fn min_anagram_length(s: &str) -> i64 {
    let letters: Vec<usize> = s.bytes().map(|b| (b - b'a') as usize).collect();
    let n = letters.len();
    for length in 1..=n {
        if n % length != 0 {
            continue;
        }
        let mut first = [0i64; 26];
        for i in 0..length {
            first[letters[i]] += 1;
        }
        let mut fits = true;
        let mut start = length;
        while fits && start < n {
            let mut block = [0i64; 26];
            for i in start..start + length {
                block[letters[i]] += 1;
            }
            fits = block == first;
            start += length;
        }
        if fits {
            return length as i64;
        }
    }
    n as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn anagrams(length: usize, copies: usize, letters: i64, seed: &mut i64) -> String {
    let t: Vec<u8> = (0..length).map(|_| (97 + next_random(seed) % letters) as u8).collect();
    let mut out: Vec<u8> = Vec::with_capacity(length * copies);
    for _ in 0..copies {
        let mut copy = t.clone();
        for i in (1..length).rev() {
            let j = (next_random(seed) % (i as i64 + 1)) as usize;
            copy.swap(i, j);
        }
        out.extend_from_slice(&copy);
    }
    String::from_utf8(out).unwrap()
}

fn main() {
    let lengths = [1usize, 2, 4, 5, 8, 10, 20, 25, 40, 100, 1000, 50000];
    let mut seed = 3138i64;
    let strings: Vec<String> = lengths.iter().map(|&length| anagrams(length, 100000 / length, 3, &mut seed)).collect();
    let mut check = 0i64;
    for _ in 0..30 {
        for s in strings.iter() {
            check = (check * 31 + min_anagram_length(s)) % 1000000007;
        }
    }
    println!("12 strings of 100000 letters, 30 rounds: checksum {check}");
}
