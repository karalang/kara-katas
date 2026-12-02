// LeetCode #1813: Sentence Similarity III -- the bench in Rust: the ★ arm
// over 5 * 10^6 calls on 1000 pairs of sentences of up to 20 words, built
// once and drawn from the checksum so far.

fn are_sentences_similar(sentence1: &str, sentence2: &str) -> bool {
    let mut short: Vec<&str> = sentence1.split(' ').collect();
    let mut long: Vec<&str> = sentence2.split(' ').collect();
    if short.len() > long.len() {
        std::mem::swap(&mut short, &mut long);
    }
    let mut front = 0;
    while front < short.len() && short[front] == long[front] {
        front += 1;
    }
    let mut back = 0;
    while back < short.len() - front && short[short.len() - 1 - back] == long[long.len() - 1 - back] {
        back += 1;
    }
    front + back == short.len()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let words = ["a", "b", "A"];
    let mut seed = 1813;
    let mut pairs: Vec<(String, String)> = Vec::new();
    for _ in 0..1000 {
        let n = 1 + next_random(&mut seed) % 20;
        let long: Vec<&str> = (0..n).map(|_| words[(next_random(&mut seed) % 3) as usize]).collect();
        let cut = next_random(&mut seed) % n;
        let taken = next_random(&mut seed) % (n - cut + 1);
        let mut short: Vec<&str> = Vec::new();
        for k in 0..n {
            if k < cut || k >= cut + taken {
                short.push(long[k as usize]);
            }
        }
        if short.is_empty() {
            short.push(long[0]);
        }
        if next_random(&mut seed) % 2 == 0 {
            let at = (next_random(&mut seed) % short.len() as i64) as usize;
            short[at] = words[(next_random(&mut seed) % 3) as usize];
        }
        pairs.push((short.join(" "), long.join(" ")));
    }
    let mut check: i64 = 0;
    for call in 0..5000000i64 {
        let (a, b) = &pairs[((check + call) % 1000) as usize];
        let answer = if call % 2 == 0 { are_sentences_similar(a, b) } else { are_sentences_similar(b, a) };
        check = (check * 3 + if answer { 1 } else { 2 }) % 1000000007;
    }
    println!("5000000 calls: checksum {}", check);
}
