// LeetCode #3274 -- the bench, in Rust, the same as color.kara: a
// square's colour is the parity of its file plus its rank, and two
// squares match when the parities do.

fn parity(square: &str) -> i64 {
    let bytes = square.as_bytes();
    ((bytes[0] - b'a') + (bytes[1] - b'1')) as i64 % 2
}

fn check_two_chessboards(coordinate1: &str, coordinate2: &str) -> bool {
    parity(coordinate1) == parity(coordinate2)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn square(index: i64) -> String {
    let file = (b'a' + (index / 8) as u8) as char;
    let rank = (b'1' + (index % 8) as u8) as char;
    format!("{}{}", file, rank)
}

fn main() {
    // 4000000 random pairs of the 64 squares, all drawn before any is
    // answered
    let mut seed = 3274;
    let squares: Vec<String> = (0..64).map(square).collect();
    let mut pairs: Vec<(usize, usize)> = Vec::new();
    for _ in 0..4000000 {
        let a = (next_random(&mut seed) % 64) as usize;
        let b = (next_random(&mut seed) % 64) as usize;
        pairs.push((a, b));
    }
    let mut same = 0i64;
    let mut check = 0i64;
    for &(a, b) in &pairs {
        let bit = if check_two_chessboards(&squares[a], &squares[b]) { 1 } else { 0 };
        same += bit;
        check = (check * 2 + bit) % 1000000007;
    }
    println!("4000000 random pairs: {} the same colour, checksum {}", same, check);
}
