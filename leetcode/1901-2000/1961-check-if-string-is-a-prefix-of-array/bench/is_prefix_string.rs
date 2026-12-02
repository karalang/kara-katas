// LeetCode #1961 bench: 100 lists of 100 random words of 1 to 20 letters
// built once, each with five strings to try, the first 10, 30 and 50 words
// joined, the 50 joined less a letter, and a random 500 letters; then
// 10^6 calls of the ★ arm, each on the list and string the checksum so far
// picks.

fn is_prefix_string(s: &str, words: &[String]) -> bool {
    // the words joined one at a time, `s` compared after each, until the
    // joined text is as long as `s`
    let mut joined = String::new();
    for w in words {
        joined.push_str(w);
        if joined.len() >= s.len() {
            return joined == s;
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_word(seed: &mut i64, n: i64) -> String {
    let mut w = String::new();
    for _ in 0..n {
        w.push((b'a' + (next_random(seed) % 26) as u8) as char);
    }
    w
}

fn main() {
    let mut seed = 1961;
    let mut lists: Vec<Vec<String>> = Vec::new();
    let mut queries: Vec<Vec<String>> = Vec::new();
    for _ in 0..100 {
        let mut words: Vec<String> = Vec::new();
        for _ in 0..100 {
            let len = 1 + next_random(&mut seed) % 20;
            words.push(random_word(&mut seed, len));
        }
        let fifty = words[0..50].join("");
        let mut q: Vec<String> = Vec::new();
        q.push(words[0..10].join(""));
        q.push(words[0..30].join(""));
        q.push(fifty.clone());
        q.push(fifty[0..fifty.len() - 1].to_string());
        q.push(random_word(&mut seed, 500));
        lists.push(words);
        queries.push(q);
    }
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        let i = (check % 100) as usize;
        let ok = is_prefix_string(&queries[i][(check % 5) as usize], &lists[i]);
        check = (check * 31 + if ok { 7 } else { 3 }) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
