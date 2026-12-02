// LeetCode #3120 bench -- the ★ arm: two tables of 26 flags, one per
// case; a letter is special when both of its flags are up.

fn number_of_special_chars(word: &str) -> i64 {
    let mut lower = [false; 26];
    let mut upper = [false; 26];
    for c in word.chars() {
        if c.is_lowercase() {
            lower[c as usize - 'a' as usize] = true;
        } else {
            upper[c as usize - 'A' as usize] = true;
        }
    }
    (0..26).filter(|&i| lower[i] && upper[i]).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (20i64, 200000i64);
    let mut seed = 3120i64;
    let words: Vec<String> = (0..count)
        .map(|w| {
            let span = 26 - w % 26;
            let upper = w % 11;
            (0..n)
                .map(|_| {
                    let letter = next_random(&mut seed) % span;
                    let base = if next_random(&mut seed) % 10 < upper { 65 } else { 97 };
                    char::from_u32((base + letter) as u32).unwrap()
                })
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for _ in 0..5 {
        for word in &words {
            check = (check * 31 + number_of_special_chars(word)) % 1000000007;
        }
    }
    println!("{count} words of {n} letters, 5 rounds: checksum {check}");
}
