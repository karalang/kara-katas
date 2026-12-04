// LeetCode #3307 -- the bench, in Rust, the same as character.kara: bit i
// of k - 1 set means the k-th character lies in the half added by
// operation i, which moved it on one letter if that operation was a 1.

fn kth_character(k: i64, operations: &[i64]) -> char {
    let mut rest = k - 1;
    let mut shifts = 0;
    let mut i = 0;
    while rest > 0 {
        if rest & 1 == 1 && operations[i] == 1 {
            shifts += 1;
        }
        rest >>= 1;
        i += 1;
    }
    (b'a' + (shifts % 26) as u8) as char
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 3600 games of 100 operations, the constraints' most, each asked for
    // 200 values of k up to 10^14, all drawn before any is answered
    let mut seed = 3307i64;
    let mut games: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..3600 {
        let operations: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 2).collect();
        let ks: Vec<i64> = (0..200)
            .map(|_| {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                let c = next_random(&mut seed);
                1 + ((a * 32768 + b) * 32768 + c) * 3 % 100000000000000
            })
            .collect();
        games.push((operations, ks));
    }
    let mut check = 0i64;
    for (operations, ks) in games.iter() {
        for &k in ks.iter() {
            check = (check * 31 + kth_character(k, operations) as i64) % 1000000007;
        }
    }
    println!("3600 games of 200 questions: checksum {}", check);
}
