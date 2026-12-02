// LeetCode #2950: Number of Divisible Substrings -- Rust mirror of
// divisible.kara (★): every start, the substring grown one letter at a
// time with its mapped sum kept as it goes.

fn mapped(c: u8) -> i64 {
    let groups = [2, 3, 3, 3, 3, 3, 3, 3, 3];
    let mut at = (c - b'a') as i64;
    let mut digit = 1;
    while at >= groups[digit - 1] {
        at -= groups[digit - 1];
        digit += 1;
    }
    digit as i64
}

fn count_divisible_substrings(word: &str) -> i64 {
    let values: Vec<i64> = word.bytes().map(mapped).collect();
    let n = values.len();
    let mut count = 0;
    for start in 0..n {
        let mut sum = 0i64;
        for end in start..n {
            sum += values[end];
            if sum % (end - start + 1) as i64 == 0 {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 20;
    let rounds = 2;
    let alphabet: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut seed = 2950;
    let cases: Vec<String> = (0..count).map(|_| (0..2000).map(|_| alphabet[(next_random(&mut seed) % 26) as usize]).collect()).collect();
    let mut check: i64 = 0;
    for round in 0..rounds {
        for word in cases.iter() {
            check = (check * 31 + count_divisible_substrings(word) + round) % 1000000007;
        }
    }
    println!("{count} words of 2000 letters, {rounds} rounds: checksum {check}");
}
