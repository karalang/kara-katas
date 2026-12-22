// LeetCode #1772 bench -- Rust: the star arm (HashMap counts and
// last-seen response keyed on borrowed word slices, stable sort_by
// on count descending) on 10 rounds of 50000 responses of 6 words
// over 1000 features; words are noise 1 time in 10, else a feature
// skewed toward low indices (t*t/1000), all from the LCG.
use std::collections::HashMap;

fn sort_features(features: &[String], responses: &[String]) -> Vec<String> {
    let mut counts: HashMap<&str, i64> = HashMap::new();
    for f in features {
        counts.insert(f.as_str(), 0);
    }
    let mut last_seen: HashMap<&str, i64> = HashMap::new();
    for (r, response) in responses.iter().enumerate() {
        for w in response.split(' ') {
            if counts.contains_key(w) && last_seen.get(w).copied().unwrap_or(-1) != r as i64 {
                last_seen.insert(w, r as i64);
                *counts.get_mut(w).unwrap() += 1;
            }
        }
    }
    let mut out = features.to_vec();
    out.sort_by(|a, b| counts[b.as_str()].cmp(&counts[a.as_str()]));
    out
}

fn feature_name(i: i64) -> String {
    let mut s = String::from("f");
    s.push((97 + i / 676) as u8 as char);
    s.push((97 + (i / 26) % 26) as u8 as char);
    s.push((97 + i % 26) as u8 as char);
    s
}

const NOISE: [&str; 5] = ["the", "like", "wow", "very", "cool"];

fn main() {
    let features: Vec<String> = (0..1000).map(feature_name).collect();
    let mut seed: i64 = 1772;
    let mut check: i64 = 0;
    for _ in 0..10 {
        let mut responses: Vec<String> = Vec::with_capacity(50000);
        for _ in 0..50000 {
            let mut s = String::new();
            for j in 0..6 {
                if j > 0 {
                    s.push(' ');
                }
                seed = (seed * 1103515245 + 12345) % 2147483648;
                let d = seed / 65536;
                if d % 10 == 0 {
                    s.push_str(NOISE[((d / 10) % 5) as usize]);
                } else {
                    let t = (d / 10) % 1000;
                    s.push_str(&features[(t * t / 1000) as usize]);
                }
            }
            responses.push(s);
        }
        let ans = sort_features(&features, &responses);
        check = (check * 131 + ans.len() as i64 + 2) % 1000000007;
        for name in &ans {
            let b = name.as_bytes();
            let idx = ((b[1] as i64 - 97) * 26 + (b[2] as i64 - 97)) * 26
                + (b[3] as i64 - 97);
            check = (check * 131 + idx + 2) % 1000000007;
        }
    }
    println!("10 rounds of 50000 responses, 1000 features: checksum {}", check);
}
