// LeetCode #1804 bench -- Rust: the ★ arm: an arena trie. All nodes live
// in one Vec; children are node indices in a per-node HashMap from
// character to index (root is node 0). Each node counts how many inserted
// words pass through it and how many end exactly there.

use std::collections::HashMap;

#[derive(Default)]
struct TrieNode {
    children: HashMap<char, usize>,
    pass: i64,
    ends: i64,
}

struct Trie {
    nodes: Vec<TrieNode>,
}

impl Trie {
    fn new() -> Trie {
        Trie {
            nodes: vec![TrieNode::default()],
        }
    }

    fn insert(&mut self, word: &str) {
        let mut cur = 0;
        self.nodes[cur].pass += 1;
        for c in word.chars() {
            let child = match self.nodes[cur].children.get(&c) {
                Some(&v) => v,
                None => {
                    let idx = self.nodes.len();
                    self.nodes.push(TrieNode::default());
                    self.nodes[cur].children.insert(c, idx);
                    idx
                }
            };
            cur = child;
            self.nodes[cur].pass += 1;
        }
        self.nodes[cur].ends += 1;
    }

    fn walk(&self, s: &str) -> Option<usize> {
        let mut cur = 0;
        for c in s.chars() {
            cur = *self.nodes[cur].children.get(&c)?;
        }
        Some(cur)
    }

    fn count_words_equal_to(&self, word: &str) -> i64 {
        self.walk(word).map_or(0, |node| self.nodes[node].ends)
    }

    fn count_words_starting_with(&self, prefix: &str) -> i64 {
        self.walk(prefix).map_or(0, |node| self.nodes[node].pass)
    }

    fn erase(&mut self, word: &str) {
        // LeetCode guarantees the word is present.
        let mut cur = 0;
        self.nodes[cur].pass -= 1;
        for c in word.chars() {
            cur = self.nodes[cur].children[&c];
            self.nodes[cur].pass -= 1;
        }
        self.nodes[cur].ends -= 1;
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn drawn_word(alpha: i64, seed: &mut i64) -> String {
    let letters: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let n = 1 + next_random(seed) % 10;
    (0..n)
        .map(|_| letters[(next_random(seed) % alpha) as usize])
        .collect()
}

fn main() {
    // 100000 drawn words over 8 letters; insert all, count prefixes for
    // all, erase half, count again. Checksum folds every answer.
    let mut seed: i64 = 1804;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..100000 {
        words.push(drawn_word(8, &mut seed));
    }
    let mut trie = Trie::new();
    for w in &words {
        trie.insert(w);
    }
    let mut check: i64 = 0;
    for w in &words {
        check = (check * 131 + trie.count_words_starting_with(w)) % 1000000007;
    }
    for i in 0..50000 {
        trie.erase(&words[i]);
    }
    for i in 50000..100000 {
        check = (check * 131 + trie.count_words_equal_to(&words[i])) % 1000000007;
    }
    println!("100000 words inserted, counted, half erased: checksum {}", check);
}
