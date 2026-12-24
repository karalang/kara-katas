// LeetCode #3499 bench -- Rust: the star arm
// (split the bytes on b'1' for the zero-run
// lengths, the largest adjacent pair via
// windows(2) as the trade gain, plus the ones
// count) on 50 random strings of length 100000
// (the constraint maximum) over the binary
// alphabet from the LCG (seed 3499). Generation
// is inside the timed region. The checksum folds
// in each answer.

fn max_active_sections(s: &[u8]) -> i64 {
    let ones = s.iter().filter(|&&b| b == b'1').count() as i64;
    let zeros: Vec<i64> = s
        .split(|&b| b == b'1')
        .map(|p| p.len() as i64)
        .filter(|&x| x > 0)
        .collect();
    let best = zeros
        .windows(2)
        .map(|w| w[0] + w[1])
        .max()
        .unwrap_or(0);
    ones + best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3499;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let s: Vec<u8> = (0..100000)
            .map(|_| b'0' + (next_random(&mut seed) % 2) as u8)
            .collect();
        check = (check * 131 + max_active_sections(&s)) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
