// LeetCode #3121 bench -- the ★ arm: the last lower-case and the first
// upper-case place of each letter; special when the first comes first.

fn number_of_special_chars(word: &str) -> i64 {
    let none = -1i64;
    let mut last_lower = [none; 26];
    let mut first_upper = [none; 26];
    for (i, c) in word.chars().enumerate() {
        if c.is_lowercase() {
            last_lower[c as usize - 'a' as usize] = i as i64;
        } else if first_upper[c as usize - 'A' as usize] == none {
            first_upper[c as usize - 'A' as usize] = i as i64;
        }
    }
    (0..26).filter(|&i| last_lower[i] != none && first_upper[i] != none && last_lower[i] < first_upper[i]).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn word(n: i64, span: i64, upper: i64, seed: &mut i64) -> String {
    (0..n)
        .map(|_| {
            let letter = next_random(seed) % span;
            let base = if next_random(seed) % 1000 < upper { 65 } else { 97 };
            char::from_u32((base + letter) as u32).unwrap()
        })
        .collect()
}

fn main() {
    let (count, n) = (20i64, 200000i64);
    let mut seed = 3121i64;
    let words: Vec<String> = (0..count)
        .map(|w| {
            let span = 26 - w % 20;
            let stray = w % 4;
            let mut s = word(n / 2, span, stray, &mut seed);
            s.push_str(&word(n / 2, span, 1000 - stray, &mut seed));
            s
        })
        .collect();
    let mut check = 0i64;
    for _ in 0..10 {
        for word in &words {
            check = (check * 31 + number_of_special_chars(word)) % 1000000007;
        }
    }
    println!("{count} words of {n} letters, 10 rounds: checksum {check}");
}
