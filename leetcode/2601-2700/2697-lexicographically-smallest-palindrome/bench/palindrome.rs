// LeetCode #2697: Lexicographically Smallest Palindrome -- the ★ arm in
// Rust, benched: two indices walk in from the ends and each mirrored pair
// becomes the smaller letter, the same workload as palindrome.kara.

fn make_smallest_palindrome(s: String) -> String {
    let mut letters: Vec<char> = s.chars().collect();
    let mut i = 0;
    let mut j = letters.len() - 1;
    while i < j {
        let m = letters[i].min(letters[j]);
        letters[i] = m;
        letters[j] = m;
        i += 1;
        j -= 1;
    }
    letters.iter().collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn main() {
    let n: i64 = 100000;
    let alphabet: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut seed = 2697i64;
    let mut letters: Vec<char> = Vec::new();
    for _ in 0..n {
        letters.push(alphabet[place(&mut seed, 26) as usize]);
    }
    let mut check: i64 = 0;
    for p in 0..1000i64 {
        for _ in 0..1000 {
            let k = place(&mut seed, n) as usize;
            letters[k] = alphabet[place(&mut seed, 26) as usize];
        }
        let s: String = letters.iter().collect();
        let answer: Vec<u8> = make_smallest_palindrome(s).into_bytes();
        for _ in 0..100 {
            check = (check * 31 + answer[place(&mut seed, n) as usize] as i64) % 1000000007;
        }
        check = (check + p) % 1000000007;
    }
    println!("1000 passes over {} letters: checksum {}", n, check);
}
