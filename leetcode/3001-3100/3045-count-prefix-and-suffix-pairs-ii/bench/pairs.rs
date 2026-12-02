// LeetCode #3045 -- the bench twin of pairs.kara in Rust.
use std::collections::HashMap;

struct Node {
    next: HashMap<(u8, u8), usize>,
    ends: i64,
}

fn count_prefix_suffix_pairs(words: &[String]) -> i64 {
    let mut nodes: Vec<Node> = vec![Node { next: HashMap::new(), ends: 0 }];
    let mut count = 0;
    for w in words {
        let letters = w.as_bytes();
        let n = letters.len();
        let mut at = 0;
        for k in 0..n {
            let key = (letters[k], letters[n - 1 - k]);
            at = match nodes[at].next.get(&key) {
                Some(&child) => child,
                None => {
                    nodes.push(Node { next: HashMap::new(), ends: 0 });
                    let child = nodes.len() - 1;
                    nodes[at].next.insert(key, child);
                    child
                }
            };
            count += nodes[at].ends;
        }
        nodes[at].ends += 1;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (10, 50000, 3);
    let mut seed = 3045;
    let mut cases: Vec<Vec<String>> = Vec::new();
    for _ in 0..count {
        let mut words = Vec::new();
        for _ in 0..size {
            let len = 1 + next_random(&mut seed) % 10;
            let mut w = String::new();
            for _ in 0..len {
                w.push_str(if next_random(&mut seed) % 4 == 0 { "b" } else { "a" });
            }
            words.push(w);
        }
        cases.push(words);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for words in cases.iter() {
            check = (check * 31 + count_prefix_suffix_pairs(words) + round) % 1000000007;
        }
    }
    println!("{} lists of {} words, {} rounds: checksum {}", count, size, rounds, check);
}
