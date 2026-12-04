// LeetCode #3304 -- the bench, in Rust, the same as character.kara: the
// character at 0-based index k - 1 has been shifted once for every 1 bit
// of k - 1, so the answer is 'a' moved on by that many letters.

fn kth_character(k: i64) -> char {
    let shifts = (k - 1).count_ones() % 26;
    (b'a' + shifts as u8) as char
}

fn main() {
    // every k from 1 to 500, the constraints' range, 36000 times over
    let mut check = 0i64;
    for _ in 0..36000 {
        for k in 1..501 {
            check = (check * 31 + kth_character(k) as i64) % 1000000007;
        }
    }
    println!("36000 rounds of k from 1 to 500: checksum {}", check);
}
