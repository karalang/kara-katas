// LeetCode #3527 bench -- Rust: the star
// arm (a HashSet per day deduplicating, a
// HashMap counting days per word) on 20
// surveys of 1000 days x 100 responses,
// words drawn from a 32-word pool by the
// LCG (seed 3527). Generation is inside
// the timed region. The checksum folds in
// each survey's answer characters, then
// its length.
use std::collections::{HashMap, HashSet};

fn find_common_response(
    responses: &[Vec<String>],
) -> String {
    let mut counts: HashMap<String, i64> =
        HashMap::new();
    for day in responses {
        let mut seen: HashSet<&String> =
            HashSet::new();
        for word in day {
            if seen.insert(word) {
                *counts
                    .entry(word.clone())
                    .or_insert(0) += 1;
            }
        }
    }
    let mut best = String::new();
    let mut best_count: i64 = 0;
    for (word, count) in counts.iter() {
        if *count > best_count
            || (*count == best_count
                && *word < best)
        {
            best = word.clone();
            best_count = *count;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn pool() -> Vec<String> {
    [
        "bad", "good", "great", "notsure",
        "ok", "fine", "poor", "meh",
        "awesome", "awful", "decent",
        "superb", "terrible", "average",
        "lovely", "dreadful", "pleasant",
        "horrible", "nice", "nasty",
        "happy", "sad", "glad", "sorry",
        "perfect", "broken", "smooth",
        "rough", "bright", "gloomy",
        "calm", "wild",
    ]
    .iter()
    .map(|s| s.to_string())
    .collect()
}

fn fold_answer(check: i64, answer: &str) -> i64 {
    let mut folded = check;
    for ch in answer.chars() {
        folded =
            (folded * 131 + ch as i64) % 1000000007;
    }
    (folded * 131 + answer.len() as i64) % 1000000007
}

fn main() {
    let words = pool();
    let mut seed: i64 = 3527;
    let mut check: i64 = 0;
    for _survey in 0..20 {
        let mut responses: Vec<Vec<String>> =
            Vec::new();
        for _day in 0..1000 {
            let mut day: Vec<String> = Vec::new();
            for _entry in 0..100 {
                let pick =
                    (next_random(&mut seed) % 32)
                        as usize;
                day.push(words[pick].clone());
            }
            responses.push(day);
        }
        check = fold_answer(
            check,
            &find_common_response(&responses),
        );
    }
    println!("20 surveys: checksum {}", check);
}
