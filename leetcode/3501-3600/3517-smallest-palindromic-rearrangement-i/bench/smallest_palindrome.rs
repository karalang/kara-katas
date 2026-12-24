// LeetCode #3517 bench -- Rust: the star
// arm (counting sort over the 26 letters:
// half of each count in 'a'..'z' order,
// then the odd-count letter, then the half
// reversed) on 20 random palindromes of
// length 100000 (the constraint maximum)
// from the LCG (seed 3517): a left half of
// 50000 letters in a..z, mirrored. Each
// case counts 100000 letters, builds the
// 100000-letter answer and folds it into
// the checksum. Generation is inside the
// timed region. The checksum folds in each
// answer's length, then each letter as
// letter - 'a' + 1.

fn smallest_palindrome(s: &[u8]) -> Vec<u8> {
    let mut counts = [0i64; 26];
    for &b in s {
        counts[(b - b'a') as usize] += 1;
    }
    let mut half: Vec<u8> = Vec::new();
    let mut middle: Vec<u8> = Vec::new();
    for c in 0..26usize {
        for _ in 0..counts[c] / 2 {
            half.push(b'a' + c as u8);
        }
        if counts[c] % 2 == 1 {
            middle = vec![b'a' + c as u8];
        }
    }
    let mut out = half.clone();
    out.extend_from_slice(&middle);
    for i in (0..half.len()).rev() {
        out.push(half[i]);
    }
    out
}

fn fold_check(check: i64, got: &[u8]) -> i64 {
    let mut check = (check * 131 + got.len() as i64) % 1000000007;
    for &b in got {
        check = (check * 131 + (b - b'a' + 1) as i64) % 1000000007;
    }
    check
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3517;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut left: Vec<u8> = Vec::new();
        for _ in 0..50000 {
            left.push(b'a' + (next_random(&mut seed) % 26) as u8);
        }
        let mut s = left.clone();
        for i in (0..left.len()).rev() {
            s.push(left[i]);
        }
        check = fold_check(check, &smallest_palindrome(&s));
    }
    println!("20 random cases: checksum {}", check);
}
