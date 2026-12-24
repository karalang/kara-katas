// LeetCode #3485 bench -- Rust: the star arm (count
// every prefix in a HashMap, keep the best and
// second-best counts and the argmax prefix per depth,
// answer each removal by checking depths from the top
// down) on 100 random instances of n = 1000 words of
// length 10 over the first 4 letters from the LCG
// (seed 3485), k = 10. Generation is inside the timed
// region. The checksum folds in each answer element.

use std::collections::HashMap;

fn longest_common_prefix(words: &[String], k: i64) -> Vec<i64> {
    let max_len = words.iter().map(|w| w.len()).max().unwrap_or(0);
    let mut counts: HashMap<String, i64> = HashMap::new();
    let mut best: Vec<i64> = vec![0; max_len + 1];
    let mut second: Vec<i64> = vec![0; max_len + 1];
    let mut argmax: Vec<String> = vec![String::new(); max_len + 1];
    for w in words {
        for d in 1..=w.len() {
            let prefix = &w[..d];
            let c = counts.get(prefix).copied().unwrap_or(0) + 1;
            counts.insert(prefix.to_string(), c);
            if prefix == argmax[d] {
                best[d] = c;
            } else if c > best[d] {
                second[d] = best[d];
                best[d] = c;
                argmax[d] = prefix.to_string();
            } else if c > second[d] {
                second[d] = c;
            }
        }
    }
    let mut top = 0;
    for d in 1..=max_len {
        if best[d] >= k {
            top = d;
        }
    }
    let mut ans: Vec<i64> = Vec::new();
    for w in words {
        let mut here = 0;
        for d in (1..=top).rev() {
            let mut eff = best[d];
            if d <= w.len() && w.starts_with(&argmax[d]) {
                eff = second[d].max(best[d] - 1);
            }
            if eff >= k {
                here = d as i64;
                break;
            }
        }
        ans.push(here);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3485;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let mut words: Vec<String> = Vec::new();
        for _i in 0..1000 {
            let mut w = String::new();
            for _j in 0..10 {
                w.push((b'a' + (next_random(&mut seed) % 4) as u8) as char);
            }
            words.push(w);
        }
        for x in longest_common_prefix(&words, 10) {
            check = (check * 131 + x) % 1000000007;
        }
    }
    println!("100 random cases: checksum {}", check);
}
