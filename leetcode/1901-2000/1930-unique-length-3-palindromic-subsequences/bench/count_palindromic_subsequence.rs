// LeetCode #1930: Unique Length-3 Palindromic Subsequences -- bench: the ★
// arm over 20 strings of 10^5 letters built once, 150 calls

fn count_palindromic_subsequence(s: &str) -> i64 {
    let bytes = s.as_bytes();
    let mut first = [-1i64; 26];
    let mut last = [-1i64; 26];
    for i in 0..bytes.len() {
        let c = (bytes[i] - b'a') as usize;
        if first[c] == -1 {
            first[c] = i as i64;
        }
        last[c] = i as i64;
    }
    let mut count = 0;
    for c in 0..26 {
        if first[c] != -1 && last[c] - first[c] >= 2 {
            let mut middle = vec![false; 26];
            for i in (first[c] + 1) as usize..last[c] as usize {
                middle[(bytes[i] - b'a') as usize] = true;
            }
            count += middle.iter().filter(|&&m| m).count() as i64;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1930;
    let mut texts: Vec<String> = Vec::new();
    for _ in 0..20 {
        texts.push((0..100000).map(|_| (b'a' + (next_random(&mut seed) % 26) as u8) as char).collect());
    }
    let mut check: i64 = 0;
    for i in 0..150i64 {
        let got = count_palindromic_subsequence(&texts[((check + i) % 20) as usize]);
        check = (check * 31 + got + i) % 1000000007;
    }
    println!("150 calls: checksum {}", check);
}
