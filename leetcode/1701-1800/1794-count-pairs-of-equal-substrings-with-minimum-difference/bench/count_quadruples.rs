// LeetCode #1794 bench -- Rust: the star arm (first/last-occurrence
// [i64; 26] tables) on 50 rounds of two 200000-char lowercase
// strings drawn from the LCG. String generation is inside the
// timed program, as in every mirror.

fn count_quadruples(first: &[u8], second: &[u8]) -> i64 {
    let mut first_at = [-1i64; 26];
    for (i, &b) in first.iter().enumerate() {
        let slot = (b - b'a') as usize;
        if first_at[slot] < 0 {
            first_at[slot] = i as i64;
        }
    }
    let mut last_at = [-1i64; 26];
    for (i, &b) in second.iter().enumerate() {
        last_at[(b - b'a') as usize] = i as i64;
    }
    let mut best: i64 = 0;
    let mut count: i64 = 0;
    for slot in 0..26 {
        if first_at[slot] >= 0 && last_at[slot] >= 0 {
            let diff = first_at[slot] - last_at[slot];
            if count == 0 || diff < best {
                best = diff;
                count = 1;
            } else if diff == best {
                count += 1;
            }
        }
    }
    count
}

fn random_string(len: usize, seed: &mut i64) -> Vec<u8> {
    let mut s = Vec::with_capacity(len);
    for _ in 0..len {
        *seed = (*seed * 1103515245 + 12345) % 2147483648;
        s.push(b'a' + ((*seed / 65536) % 26) as u8);
    }
    s
}

fn main() {
    let mut seed: i64 = 1794;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let first = random_string(200000, &mut seed);
        let second = random_string(200000, &mut seed);
        check = (check * 131 + count_quadruples(&first, &second) + 2) % 1000000007;
    }
    println!("50 rounds of 200000 chars each: checksum {}", check);
}
