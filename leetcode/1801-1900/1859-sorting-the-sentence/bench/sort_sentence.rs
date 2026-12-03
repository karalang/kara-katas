// LeetCode #1859: Sorting the Sentence -- the bench in Rust: the ★ arm over
// 1000000 calls on 1000 shuffled sentences of 9 words of 1 to 20 letters,
// built once, each call's sentence drawn from the checksum so far. Each
// call is handed a borrow of the sentence, not a copy.

fn sort_sentence(s: &str) -> String {
    let mut slots: Vec<String> = vec![String::new(); 9];
    let mut count = 0;
    for word in s.split(' ') {
        let n = word.len();
        let place = (word.as_bytes()[n - 1] - b'1') as usize;
        slots[place] = word[..n - 1].to_string();
        count += 1;
    }
    slots[..count].join(" ")
}

static mut SEED: i64 = 1859;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let mut sentences: Vec<String> = Vec::new();
    for _ in 0..1000 {
        let mut order: Vec<i64> = (1..10).collect();
        for k in (1..9).rev() {
            let j = (next_random() % (k as i64 + 1)) as usize;
            order.swap(k, j);
        }
        let mut words: Vec<String> = Vec::new();
        for &k in &order {
            let mut word = String::new();
            for _ in 0..1 + next_random() % 20 {
                let r = next_random() % 52;
                word.push((if r < 26 { 65 + r } else { 71 + r }) as u8 as char);
            }
            word.push_str(&k.to_string());
            words.push(word);
        }
        sentences.push(words.join(" "));
    }
    let mut check: i64 = 0;
    for call in 0..1000000i64 {
        let out = sort_sentence(&sentences[((check * 7 + call) % 1000) as usize]);
        let n = out.len();
        check = (check * 31 + n as i64 + out.as_bytes()[n / 2] as i64) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
