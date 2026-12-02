// LeetCode #3088 bench -- the ★ arm's mirror: the letters sorted, and
// each place from the middle on that faces its own letter swapped past
// the run.

fn make_anti_palindrome(s: &str) -> String {
    let mut t: Vec<char> = s.chars().collect();
    t.sort();
    let n = t.len();
    let m = n / 2;
    let mut i = m;
    let mut j = m;
    while j < n && t[j] == t[m] {
        j += 1;
    }
    while i < n && t[i] == t[n - 1 - i] {
        if j >= n {
            return "-1".to_string();
        }
        t.swap(i, j);
        i += 1;
        j += 1;
    }
    t.iter().collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (50usize, 200000usize);
    let letters: Vec<char> = "abc".chars().collect();
    let mut seed: i64 = 3088;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let s: String = (0..size).map(|_| letters[(next_random(&mut seed) % 3) as usize]).collect();
        cases.push(s);
    }
    let mut check: i64 = 0;
    for s in cases.iter() {
        for b in make_anti_palindrome(s).bytes() {
            check = (check * 131 + b as i64) % 1000000007;
        }
    }
    println!("{} strings of {} letters: checksum {}", count, size, check);
}
