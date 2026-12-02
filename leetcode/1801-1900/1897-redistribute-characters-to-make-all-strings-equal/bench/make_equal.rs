// LeetCode #1897: Redistribute Characters to Make All Strings Equal --
// the bench in Rust: the ★ arm over 20000 calls on 20 lists of 100 words
// of 100 letters, built once, each call's list drawn from the checksum so
// far. Each call is handed the list itself, not a copy.

fn make_equal(words: &[String]) -> bool {
    let n = words.len() as i64;
    let mut counts = [0i64; 26];
    for w in words {
        for b in w.bytes() {
            counts[(b - b'a') as usize] += 1;
        }
    }
    counts.iter().all(|c| c % n == 0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1897i64;
    let mut cases: Vec<Vec<String>> = Vec::new();
    for c in 0..20 {
        let mut base: Vec<u8> = Vec::new();
        for _ in 0..100 {
            base.push(b'a' + (next_random(&mut seed) % 26) as u8);
        }
        let mut words: Vec<Vec<u8>> = Vec::new();
        for _ in 0..100 {
            let mut w = base.clone();
            for i in (1..100usize).rev() {
                let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
                w.swap(i, j);
            }
            words.push(w);
        }
        if c % 2 == 1 {
            let k = (next_random(&mut seed) % 100) as usize;
            let at = (next_random(&mut seed) % 100) as usize;
            words[k][at] = b'a' + (next_random(&mut seed) % 26) as u8;
        }
        cases.push(words.into_iter().map(|w| String::from_utf8(w).unwrap()).collect());
    }
    let mut check: i64 = 0;
    for call in 0..20000i64 {
        let ws = &cases[((check * 7 + call) % 20) as usize];
        check = (check * 31 + if make_equal(ws) { 2 } else { 1 }) % 1000000007;
    }
    println!("20000 calls: checksum {}", check);
}
