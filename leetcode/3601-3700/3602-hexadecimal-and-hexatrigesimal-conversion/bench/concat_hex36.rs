// LeetCode #3602 bench -- Rust: the star
// arm (iterative div/mod with a digit
// table: square in base 16, cube in base
// 36, uppercase, concatenated) on 1000000
// random n in 1..=1000 from the LCG (seed
// 3602). Each case draws n, converts, and
// folds the answer into the checksum.
// Generation is inside the timed region.
// The checksum folds in each answer's
// length, then each character's byte
// value.

const TABLE: &[u8] =
    b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";

fn to_base(mut x: i64, base: i64) -> Vec<u8> {
    if x == 0 {
        return vec![b'0'];
    }
    let mut digits: Vec<u8> = Vec::new();
    while x > 0 {
        digits.push(TABLE[(x % base) as usize]);
        x /= base;
    }
    digits.iter().rev().cloned().collect()
}

fn concat_hex36(n: i64) -> Vec<u8> {
    if n <= 0 {
        return b"00".to_vec();
    }
    let mut out = to_base(n * n, 16);
    out.extend(to_base(n * n * n, 36));
    out
}

fn fold_check(check: i64, got: &[u8]) -> i64 {
    let mut check =
        (check * 131 + got.len() as i64) % 1000000007;
    for &b in got {
        check = (check * 131 + b as i64) % 1000000007;
    }
    check
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3602;
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        let n = next_random(&mut seed) % 1000 + 1;
        check = fold_check(check, &concat_hex36(n));
    }
    println!("1000000 random cases: checksum {}", check);
}
