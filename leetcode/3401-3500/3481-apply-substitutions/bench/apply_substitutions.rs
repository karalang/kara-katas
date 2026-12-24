// LeetCode #3481 bench -- Rust: the star arm
// (memoised depth-first expansion through a cache
// HashMap) on 5000 copies of the doubling chain: ten
// keys A..J with A = "ab" and each later value
// "%prev%%prev%", text every key's placeholder joined
// by '_', so each result is 2055 chars (segment
// lengths 2, 4, ..., 1024 plus 9 separators). The
// replacements and text are rebuilt inside the timed
// region for every case; the checksum folds in each
// result's length and then each byte.

use std::collections::HashMap;

fn expand_key(
    key: &str,
    raw: &HashMap<String, String>,
    cache: &mut HashMap<String, String>,
) -> String {
    if let Some(hit) = cache.get(key) {
        return hit.clone();
    }
    let value = raw.get(key).unwrap().clone();
    let chars: Vec<char> = value.chars().collect();
    let mut out = String::new();
    let mut i = 0;
    while i < chars.len() {
        if chars[i] == '%' {
            let dep = chars[i + 1].to_string();
            out.push_str(&expand_key(&dep, raw, cache));
            i += 3;
        } else {
            out.push(chars[i]);
            i += 1;
        }
    }
    cache.insert(key.to_string(), out.clone());
    out
}

fn apply_substitutions(
    replacements: &[Vec<String>],
    text: &str,
) -> String {
    let mut raw: HashMap<String, String> = HashMap::new();
    for r in replacements {
        raw.insert(r[0].clone(), r[1].clone());
    }
    let mut cache: HashMap<String, String> = HashMap::new();
    let chars: Vec<char> = text.chars().collect();
    let mut out = String::new();
    let mut i = 0;
    while i < chars.len() {
        if chars[i] == '%' {
            let key = chars[i + 1].to_string();
            out.push_str(&expand_key(&key, &raw, &mut cache));
            i += 3;
        } else {
            out.push(chars[i]);
            i += 1;
        }
    }
    out
}

fn build_case() -> (Vec<Vec<String>>, String) {
    let keys: Vec<char> = "ABCDEFGHIJ".chars().collect();
    let mut replacements: Vec<Vec<String>> =
        vec![vec!["A".to_string(), "ab".to_string()]];
    for i in 1..10 {
        replacements.push(vec![
            keys[i].to_string(),
            format!("%{}%%{}%", keys[i - 1], keys[i - 1]),
        ]);
    }
    let parts: Vec<String> =
        (0..10).map(|i| format!("%{}%", keys[i])).collect();
    (replacements, parts.join("_"))
}

fn main() {
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let (replacements, text) = build_case();
        let got = apply_substitutions(&replacements, &text);
        check = (check * 131 + got.len() as i64) % 1000000007;
        for b in got.bytes() {
            check = (check * 131 + b as i64) % 1000000007;
        }
    }
    println!("5000 cases: checksum {}", check);
}
