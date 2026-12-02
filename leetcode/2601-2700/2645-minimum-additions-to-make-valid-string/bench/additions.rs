// LeetCode #2645: Minimum Additions to Make Valid String -- the ★ arm in
// Rust, benched: a new copy of "abc" wherever a letter is not after the
// one before it, 3 per copy minus the length, and the same workload as
// additions.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn add_minimum(letters: &[u8]) -> i64 {
    let mut copies = 1i64;
    for i in 1..letters.len() {
        if letters[i] <= letters[i - 1] {
            copies += 1;
        }
    }
    3 * copies - letters.len() as i64
}

fn main() {
    let n = 1000000i64;
    let abc = [b'a', b'b', b'c'];
    let mut seed = 2645i64;
    let mut letters: Vec<u8> = (0..n).map(|_| abc[(next_random(&mut seed) % 3) as usize]).collect();
    let mut check: i64 = 0;
    for pass in 0..150i64 {
        for _ in 0..100 {
            let hi = next_random(&mut seed);
            let i = ((hi * 32768 + next_random(&mut seed)) % n) as usize;
            letters[i] = abc[(next_random(&mut seed) % 3) as usize];
        }
        check = (check * 1009 + add_minimum(&letters) + pass) % 1000000007;
    }
    println!("150 passes over 1000000 letters: checksum {}", check);
}
