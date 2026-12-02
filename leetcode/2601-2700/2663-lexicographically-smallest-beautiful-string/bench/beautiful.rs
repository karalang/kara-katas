// LeetCode #2663: Lexicographically Smallest Beautiful String -- the ★ arm
// in Rust, benched: the last place that can take a larger fitting letter
// takes the smallest, and every place after it the smallest that fits; the
// same workload as beautiful.kara.

fn fits(letters: &[i64], i: usize, c: i64) -> bool {
    (i < 1 || letters[i - 1] != c) && (i < 2 || letters[i - 2] != c)
}

fn smallest_beautiful_string(s: &str, k: i64) -> String {
    let mut letters: Vec<i64> = s.chars().map(|c| c as i64 - 'a' as i64).collect();
    let n = letters.len();
    let mut i = n as i64 - 1;
    while i >= 0 {
        let iu = i as usize;
        let mut c = letters[iu] + 1;
        while c < k && !fits(&letters, iu, c) {
            c += 1;
        }
        if c < k {
            letters[iu] = c;
            for j in iu + 1..n {
                let mut d = 0;
                while !fits(&letters, j, d) {
                    d += 1;
                }
                letters[j] = d;
            }
            let mut out = String::new();
            for &c in letters.iter() {
                out.push((b'a' + c as u8) as char);
            }
            return out;
        }
        i -= 1;
    }
    String::new()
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
    let n = 100000usize;
    let k = 4i64;
    let mut seed = 2663i64;
    let mut letters: Vec<i64> = Vec::new();
    for i in 0..n {
        let mut c = next_random(&mut seed) % k;
        while (i >= 1 && letters[i - 1] == c) || (i >= 2 && letters[i - 2] == c) {
            c = next_random(&mut seed) % k;
        }
        letters.push(c);
    }
    let mut s = String::new();
    for &c in letters.iter() {
        s.push((b'a' + c as u8) as char);
    }
    let mut check: i64 = 0;
    for pass in 0..600i64 {
        let p = (place(&mut seed, n as i64 - 10) + 10) as usize;
        let mut tail: Vec<i64> = s.chars().map(|c| c as i64 - 'a' as i64).collect();
        for j in p..n {
            let mut c = k - 1;
            while tail[j - 1] == c || tail[j - 2] == c {
                c -= 1;
            }
            tail[j] = c;
        }
        let mut t = String::new();
        for &c in tail.iter() {
            t.push((b'a' + c as u8) as char);
        }
        let answer = smallest_beautiful_string(&t, k);
        check = (check * 1009 + answer.len() as i64 + pass) % 1000000007;
        let bytes = answer.as_bytes();
        for j in (0..answer.len()).step_by(1000) {
            check = (check * 31 + bytes[j] as i64) % 1000000007;
        }
        s = answer;
    }
    println!("600 passes over a string of 100000 letters: checksum {}", check);
}
