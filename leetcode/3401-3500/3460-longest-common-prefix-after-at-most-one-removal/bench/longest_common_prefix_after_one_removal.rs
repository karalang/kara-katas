// LeetCode #3460 bench -- Rust: the star arm (two
// pointers, one skip: matching letters advance both, the
// first mismatch spends the one removal on s[i], a second
// mismatch ends the prefix) on 500 random cases from the
// LCG: t is 6..10 blocks of 2000..4000 copies of one
// letter drawn from a..d, and s is t with one extra
// letter from a..d inserted at a random position, so the
// scan runs the full length of both strings. The checksum
// folds in each answer.

fn longest_common_prefix(s: &str, t: &str) -> i64 {
    let a = s.as_bytes();
    let b = t.as_bytes();
    let (mut i, mut j) = (0usize, 0usize);
    let mut removed = false;
    while i < a.len() && j < b.len() {
        if a[i] == b[j] {
            i += 1;
            j += 1;
        } else if removed {
            break;
        } else {
            removed = true;
            i += 1;
        }
    }
    j as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3460;
    let mut check: i64 = 0;
    for _ in 0..500 {
        let blocks = 6 + next_random(&mut seed) % 5;
        let mut t_bytes: Vec<u8> = Vec::new();
        for _b in 0..blocks {
            let letter = (next_random(&mut seed) % 4) as u8;
            let len = (2000 + next_random(&mut seed) % 2001) as usize;
            t_bytes.extend(std::iter::repeat(b'a' + letter).take(len));
        }
        let pos = (next_random(&mut seed) % (t_bytes.len() as i64 + 1)) as usize;
        let ins = (next_random(&mut seed) % 4) as u8;
        let mut s_bytes: Vec<u8> = Vec::with_capacity(t_bytes.len() + 1);
        s_bytes.extend_from_slice(&t_bytes[..pos]);
        s_bytes.push(b'a' + ins);
        s_bytes.extend_from_slice(&t_bytes[pos..]);
        let s = String::from_utf8(s_bytes).unwrap();
        let t = String::from_utf8(t_bytes).unwrap();
        check = (check * 131 + longest_common_prefix(&s, &t)) % 1000000007;
    }
    println!("500 random cases: checksum {}", check);
}
