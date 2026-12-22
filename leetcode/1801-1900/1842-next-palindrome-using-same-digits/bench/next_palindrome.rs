// LeetCode #1842 bench -- Rust: the ★ arm (next permutation of the
// first half, mirrored) on 20000 rounds of a 1000-digit palindrome
// whose half is 500 digits drawn from the LCG, the first nonzero.

fn next_palindrome(num: &[u8]) -> Vec<u8> {
    let h = num.len() / 2;
    let mut half = num[..h].to_vec();
    let mut i = h as i64 - 2;
    while i >= 0 && half[i as usize] >= half[i as usize + 1] {
        i -= 1;
    }
    if i < 0 {
        return Vec::new();
    }
    let i = i as usize;
    let mut j = h - 1;
    while half[j] <= half[i] {
        j -= 1;
    }
    half.swap(i, j);
    half[i + 1..].reverse();
    let mut out = half.clone();
    if num.len() % 2 == 1 {
        out.push(num[h]);
    }
    for k in (0..h).rev() {
        out.push(half[k]);
    }
    out
}

fn main() {
    let mut seed: i64 = 1842;
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let mut half = Vec::with_capacity(500);
        seed = (seed * 1103515245 + 12345) % 2147483648;
        half.push(b'1' + ((seed / 65536) % 9) as u8);
        for _ in 1..500 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            half.push(b'0' + ((seed / 65536) % 10) as u8);
        }
        let mut num = half.clone();
        for k in (0..500).rev() {
            num.push(half[k]);
        }
        let got = next_palindrome(&num);
        check = (check * 131 + got.len() as i64) % 1000000007;
        for b in got.iter() {
            check = (check * 131 + *b as i64) % 1000000007;
        }
    }
    println!("20000 rounds of 1000 digits: checksum {}", check);
}
