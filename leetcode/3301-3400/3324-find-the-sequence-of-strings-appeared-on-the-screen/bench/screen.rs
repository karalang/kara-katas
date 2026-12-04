// LeetCode #3324 -- the bench in Rust, the ★ arm: one buffer of bytes;
// for each letter of the target, key 1 puts an `a` on the end, and key 2
// moves the last letter on until it is the target's; the screen is copied
// out as a `String` after every press. 3200 targets of 400 letters.

fn string_sequence(target: &str) -> Vec<String> {
    let mut screen: Vec<u8> = Vec::new();
    let mut seen: Vec<String> = Vec::new();
    for c in target.bytes() {
        screen.push(b'a');
        seen.push(String::from_utf8(screen.clone()).unwrap());
        while screen[screen.len() - 1] != c {
            let last = screen.len() - 1;
            screen[last] += 1;
            seen.push(String::from_utf8(screen.clone()).unwrap());
        }
    }
    seen
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_target(seed: &mut i64, n: i64, top: i64) -> String {
    let letters = "abcdefghijklmnopqrstuvwxyz";
    let mut parts: Vec<String> = Vec::new();
    for _ in 0..n {
        let at = (next_random(seed) % top) as usize;
        parts.push(letters[at..at + 1].to_string());
    }
    parts.join("")
}

fn main() {
    // 3200 targets of 400 letters, the constraints' most, drawn at random,
    // all before any is answered; each string folded by its length and
    // last letter
    let mut seed: i64 = 3324;
    let targets: Vec<String> = (0..3200).map(|_| random_target(&mut seed, 400, 26)).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for target in &targets {
        for s in string_sequence(target) {
            total += 1;
            let b = s.as_bytes();
            check = (check * 31 + s.len() as i64 * 26 + b[b.len() - 1] as i64) % 1000000007;
        }
    }
    println!("{} targets of 400 letters: {} strings, checksum {}", targets.len(), total, check);
}
