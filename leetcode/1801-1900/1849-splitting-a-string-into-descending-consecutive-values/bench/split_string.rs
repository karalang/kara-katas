// LeetCode #1849: Splitting a String Into Descending Consecutive Values --
// the bench in Rust: the ★ arm over 5 * 10^5 calls on one list of 10^4
// strings of up to 20 digits, built once, half a run of values from up to
// 32767 down, as many as fit, half 20 digits from 0 to 2, each call's
// string drawn from the checksum so far. Each call is handed a `&str` of
// the string, not a copy.

fn rest_descends(digits: &[i64], at: usize, prev: i64) -> bool {
    if at == digits.len() {
        return true;
    }
    let mut value = 0;
    for end in at..digits.len() {
        value = value * 10 + digits[end];
        if value == prev - 1 && rest_descends(digits, end + 1, value) {
            return true;
        }
        if value >= prev {
            return false;
        }
    }
    false
}

fn split_string(s: &str) -> bool {
    let digits: Vec<i64> = s.chars().map(|c| c.to_digit(10).unwrap() as i64).collect();
    let mut first = 0;
    for end in 0..digits.len() - 1 {
        first = first * 10 + digits[end];
        if first >= 10_000_000_000 {
            return false;
        }
        if rest_descends(&digits, end + 1, first) {
            return true;
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1849;
    let mut strings: Vec<String> = Vec::new();
    for i in 0..10000 {
        let mut s = String::new();
        if i % 2 == 0 {
            let mut value = next_random(&mut seed);
            while value >= 0 && s.len() + value.to_string().len() <= 20 {
                s.push_str(&value.to_string());
                value -= 1;
            }
        } else {
            for _ in 0..20 {
                s.push(char::from_digit((next_random(&mut seed) % 3) as u32, 10).unwrap());
            }
        }
        strings.push(s);
    }
    let mut check: i64 = 0;
    for call in 0..500000i64 {
        let split = split_string(&strings[((check * 7 + call) % 10000) as usize]);
        check = (check * 31 + if split { 2 } else { 1 }) % 1000000007;
    }
    println!("500000 calls: checksum {}", check);
}
