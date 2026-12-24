// LeetCode #3498 bench -- Rust: the star arm
// (enumerate/map/sum over the bytes, each term
// the 1-based index times the reversed-alphabet
// position b'z' - b + 1) on 5000 random strings
// of length 1000 (the constraint maximum) over
// the full alphabet from the LCG (seed 3498).
// Generation is inside the timed region. The
// checksum folds in each answer.

fn reverse_degree(s: &[u8]) -> i64 {
    s.iter()
        .enumerate()
        .map(|(i, &b)| (i as i64 + 1) * (b'z' - b + 1) as i64)
        .sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3498;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let s: Vec<u8> = (0..1000)
            .map(|_| b'a' + (next_random(&mut seed) % 26) as u8)
            .collect();
        check = (check * 131 + reverse_degree(&s)) % 1000000007;
    }
    println!("5000 random cases: checksum {}", check);
}
