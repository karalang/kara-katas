// LeetCode #3270 -- the bench, in Rust, the same as key.kara: for each
// of the four places, the smallest of the three numbers' digits there.

fn generate_key(num1: i64, num2: i64, num3: i64) -> i64 {
    let mut key = 0;
    let mut place = 1;
    for _ in 0..4 {
        let digit = (num1 / place % 10).min(num2 / place % 10).min(num3 / place % 10);
        key += digit * place;
        place *= 10;
    }
    key
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 2000000 random triples from 1 to 9999, the constraints' range, all
    // drawn before any is answered
    let mut seed = 3270;
    let mut triples: Vec<(i64, i64, i64)> = Vec::new();
    for _ in 0..2000000 {
        let a = 1 + next_random(&mut seed) % 9999;
        let b = 1 + next_random(&mut seed) % 9999;
        let c = 1 + next_random(&mut seed) % 9999;
        triples.push((a, b, c));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for &(a, b, c) in &triples {
        let key = generate_key(a, b, c);
        total += key;
        check = (check * 31 + key) % 1000000007;
    }
    println!("2000000 random triples: key sum {}, checksum {}", total, check);
}
