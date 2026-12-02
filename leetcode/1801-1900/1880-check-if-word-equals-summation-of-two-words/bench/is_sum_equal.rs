// LeetCode #1880: Check if Word Equals Summation of Two Words -- the bench
// in Rust: the same ★ algorithm and workload as is_sum_equal.kara.

fn value(word: &str) -> i64 {
    let mut v = 0;
    for b in word.bytes() {
        v = v * 10 + (b - b'a') as i64;
    }
    v
}

fn is_sum_equal(first_word: &str, second_word: &str, target_word: &str) -> bool {
    value(first_word) + value(second_word) == value(target_word)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1880;
    let mut triples: Vec<Vec<String>> = Vec::new();
    for _ in 0..1000 {
        let mut words: Vec<String> = Vec::new();
        for _ in 0..3 {
            let n = 1 + next_random(&mut seed) % 8;
            let w: String = (0..n).map(|_| (b'a' + (next_random(&mut seed) % 10) as u8) as char).collect();
            words.push(w);
        }
        if next_random(&mut seed) % 2 == 0 {
            let digits = format!("{}", value(&words[0]) + value(&words[1]));
            words[2] = digits.bytes().map(|c| (b'a' + (c - b'0')) as char).collect();
        }
        triples.push(words);
    }
    let mut check: i64 = 0;
    for call in 0..10000000i64 {
        let w = &triples[((check * 7 + call) % 1000) as usize];
        let yes = is_sum_equal(&w[0], &w[1], &w[2]);
        check = (check * 31 + if yes { 2 } else { 1 }) % 1000000007;
    }
    println!("10000000 calls: checksum {check}");
}
