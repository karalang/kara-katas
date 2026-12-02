// LeetCode #2575: Find the Divisibility Array of a String -- the ★ arm's
// running remainder, benched; mirrors divisibility.kara.

fn divisibility_array(word: &str, m: i64) -> Vec<i64> {
    let mut rest = 0;
    let mut div = Vec::new();
    for &b in word.as_bytes() {
        rest = (rest * 10 + (b - b'0') as i64) % m;
        div.push(if rest == 0 { 1 } else { 0 });
    }
    div
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2575;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..100 {
        words.push((0..5000).map(|_| (b'0' + (next_random(&mut seed) % 10) as u8) as char).collect());
    }
    let count = words.len();
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let m = next_random(&mut seed) % 1000 + 1;
            let div = divisibility_array(&words[(start + i) % count], m);
            let mut sum = 0;
            for (j, d) in div.iter().enumerate() {
                sum += d * (j as i64 + 1);
            }
            check = (check * 31 + sum + pass) % 1000000007;
        }
    }
    println!("200 passes over 100 words of 5000 digits: checksum {}", check);
}
