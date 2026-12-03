// LeetCode #3292 -- the bench, in Rust, the same as valid.kara: an
// Aho-Corasick automaton over the words gives the longest valid string
// ending at each position of the target, and from the end the longest
// last piece is taken each time.
use std::collections::VecDeque;

fn min_valid_strings(words: &Vec<String>, target: &String) -> i64 {
    let mut next: Vec<i64> = vec![-1; 26];
    let mut depth: Vec<i64> = vec![0];
    for word in words.iter() {
        let mut node = 0usize;
        for &c in word.as_bytes().iter() {
            let letter = (c - b'a') as usize;
            if next[node * 26 + letter] < 0 {
                next[node * 26 + letter] = depth.len() as i64;
                depth.push(depth[node] + 1);
                next.extend(std::iter::repeat(-1).take(26));
            }
            node = next[node * 26 + letter] as usize;
        }
    }
    let mut link: Vec<usize> = vec![0; depth.len()];
    let mut queue: VecDeque<usize> = VecDeque::new();
    for letter in 0..26 {
        if next[letter] < 0 {
            next[letter] = 0;
        } else {
            queue.push_back(next[letter] as usize);
        }
    }
    while let Some(node) = queue.pop_front() {
        for letter in 0..26 {
            let child = next[node * 26 + letter];
            if child < 0 {
                next[node * 26 + letter] = next[link[node] * 26 + letter];
            } else {
                link[child as usize] = next[link[node] * 26 + letter] as usize;
                queue.push_back(child as usize);
            }
        }
    }
    let text = target.as_bytes();
    let n = text.len();
    let mut ending: Vec<i64> = vec![0; n];
    let mut state = 0usize;
    for j in 0..n {
        state = next[state * 26 + (text[j] - b'a') as usize] as usize;
        ending[j] = depth[state];
    }
    let mut pieces = 0i64;
    let mut at = n;
    while at > 0 {
        if ending[at - 1] == 0 {
            return -1;
        }
        at -= ending[at - 1] as usize;
        pieces += 1;
    }
    pieces
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn text_of(length: i64, letters: i64, seed: &mut i64) -> String {
    let mut text = String::new();
    for _ in 0..length {
        text.push((97 + next_random(seed) % letters) as u8 as char);
    }
    text
}

fn main() {
    // 12 cases of 20 words of 5000 letters over a and b, the
    // constraints' most, and a target of 50000 made of prefixes of 100 to
    // 4999 letters of the words, all drawn before any is answered
    let mut seed = 3292i64;
    let mut cases: Vec<(Vec<String>, String)> = Vec::new();
    for _ in 0..12 {
        let words: Vec<String> = (0..20).map(|_| text_of(5000, 2, &mut seed)).collect();
        let mut target = String::new();
        while target.len() < 50000 {
            let word = &words[(next_random(&mut seed) % 20) as usize];
            let length = (100 + next_random(&mut seed) % 4900) as usize;
            target.push_str(&word[0..length]);
        }
        target.truncate(50000);
        cases.push((words, target));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (words, target) in cases.iter() {
        let pieces = min_valid_strings(words, target);
        total += pieces;
        check = (check * 31 + pieces + 1) % 1000000007;
    }
    println!("12 cases of 20 words and 50000 letters: piece sum {}, checksum {}", total, check);
}
