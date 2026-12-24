// LeetCode #3456 bench -- Rust: the star arm (a special
// substring is exactly a maximal run of length k, found by
// chunk_by over the bytes) on 2000 random strings from the
// LCG: 8000..12000 letters over a/b, k in 14..18 -- long
// enough that a run of exactly k is uncommon, so most cases
// scan the whole string. The checksum folds in each answer.

fn has_special_substring(s: &str, k: usize) -> bool {
    s.as_bytes()
        .chunk_by(|a, b| a == b)
        .any(|run| run.len() == k)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3456;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = (8000 + next_random(&mut seed) % 4001) as usize;
        let k = (14 + next_random(&mut seed) % 5) as usize;
        let bytes: Vec<u8> = (0..n)
            .map(|_| b'a' + (next_random(&mut seed) % 2) as u8)
            .collect();
        let s = String::from_utf8(bytes).unwrap();
        check = (check * 131 + if has_special_substring(&s, k) { 1 } else { 0 }) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
