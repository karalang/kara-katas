// LeetCode #2450 bench -- Rust: the star arm (closed form
// 2^(n - k + 1) by binary exponentiation) on 2000 random
// cases from the LCG: 1..10000 bits each, k uniform in 1..n.
// The arm itself only reads the length, so this mostly
// measures generating the strings.

fn count_distinct_strings(s: &str, k: i64) -> i64 {
    let mut exp = s.len() as i64 - k + 1;
    let mut base = 2;
    let mut ans = 1;
    while exp > 0 {
        if exp % 2 == 1 {
            ans = ans * base % 1000000007;
        }
        base = base * base % 1000000007;
        exp /= 2;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2450;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 1 + next_random(&mut seed) % 10000;
        let bytes: Vec<u8> = (0..n)
            .map(|_| b'0' + (next_random(&mut seed) % 2) as u8)
            .collect();
        let s = String::from_utf8(bytes).unwrap();
        let k = 1 + next_random(&mut seed) % n;
        let got = count_distinct_strings(&s, k);
        check = (check * 131 + got) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
