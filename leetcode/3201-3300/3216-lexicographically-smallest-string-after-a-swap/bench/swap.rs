// Mirror of swap.kara (the ★ arm) and its bench.

fn get_smallest_string(s: &str) -> String {
    let mut digits: Vec<char> = s.chars().collect();
    for i in 0..digits.len() - 1 {
        let a = digits[i].to_digit(10).unwrap();
        let b = digits[i + 1].to_digit(10).unwrap();
        if a > b && a % 2 == b % 2 {
            digits.swap(i, i + 1);
            break;
        }
    }
    digits.iter().collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(n: usize, low: i64, width: i64, seed: &mut i64) -> String {
    (0..n).map(|_| char::from_digit((low + next_random(seed) % width) as u32, 10).unwrap()).collect()
}

fn main() {
    let mut seed = 3216;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..1000 {
        let width = 2 + next_random(&mut seed) % 9;
        let low = next_random(&mut seed) % (11 - width);
        strings.push(draw(100, low, width, &mut seed));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..1200 {
        for (t, s) in strings.iter().enumerate() {
            let out = get_smallest_string(s);
            let d = out.as_bytes()[(t + r) % 100] as i64;
            total += d;
            check = (check * 31 + d) % 1000000007;
        }
    }
    println!("1000 strings of 100 digits, 1200 rounds: digit sum {}, checksum {}", total, check);
}
