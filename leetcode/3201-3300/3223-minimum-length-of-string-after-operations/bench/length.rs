// LeetCode #3223 -- count each letter: an operation removes two copies
// of one letter and keeps a third between them, so a letter seen c
// times can be brought down to 1 when c is odd and to 2 when c is even
// and not zero, and no lower. The counts kept in an array of 26. O(n)

fn minimum_length(s: &String) -> i64 {
    let mut counts = [0i64; 26];
    for c in s.chars() {
        counts[c as usize - 'a' as usize] += 1;
    }
    counts.iter().map(|&c| if c == 0 { 0 } else if c % 2 == 1 { 1 } else { 2 }).sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn letters(count: i64, alphabet: i64, seed: &mut i64) -> String {
    let mut s = String::new();
    for _ in 0..count {
        let letter = 97 + next_random(seed) % alphabet;
        s.push(char::from_u32(letter as u32).unwrap());
    }
    s
}

fn main() {
    let mut seed = 3223;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..20 {
        let alphabet = 1 + next_random(&mut seed) % 26;
        strings.push(letters(200000, alphabet, &mut seed));
    }
    let mut total = 0;
    let mut check: i64 = 0;
    for _ in 0..10 {
        for s in strings.iter() {
            let length = minimum_length(s);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
    }
    println!("20 strings of 200000 letters, 10 rounds: length sum {total}, checksum {check}");
}
