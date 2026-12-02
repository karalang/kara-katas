// LeetCode #2933: High-Access Employees -- the bench's Rust mirror (see
// access.kara).
use std::collections::HashMap;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn find_high_access_employees(access_times: &[Vec<String>]) -> Vec<String> {
    let mut by_name: HashMap<String, Vec<i64>> = HashMap::new();
    for entry in access_times {
        let hours: i64 = entry[1][0..2].parse().unwrap();
        let minutes: i64 = entry[1][2..4].parse().unwrap();
        by_name.entry(entry[0].clone()).or_default().push(hours * 60 + minutes);
    }
    let mut high = Vec::new();
    for (name, times) in by_name.iter_mut() {
        times.sort();
        if (2..times.len()).any(|i| times[i] - times[i - 2] < 60) {
            high.push(name.clone());
        }
    }
    high
}

fn main() {
    let (count, rounds) = (20000usize, 5i64);
    let letters: Vec<char> = ('a'..='z').collect();
    let mut seed = 2933i64;
    let mut logs: Vec<Vec<Vec<String>>> = Vec::new();
    for c in 0..count {
        let mut names: Vec<String> = Vec::new();
        for _ in 0..10 {
            let len = 1 + next_random(&mut seed) % 10;
            let mut name = String::new();
            for _ in 0..len {
                name.push(letters[(next_random(&mut seed) % 26) as usize]);
            }
            names.push(name);
        }
        let span = if c % 2 == 0 { 1440 } else { 60 };
        let start = next_random(&mut seed) % (1440 - span + 1);
        let log: Vec<Vec<String>> = (0..100)
            .map(|_| {
                let minute = start + next_random(&mut seed) % span;
                let who = names[(next_random(&mut seed) % 10) as usize].clone();
                vec![who, format!("{:02}{:02}", minute / 60, minute % 60)]
            })
            .collect();
        logs.push(log);
    }
    let mut found = 0usize;
    let mut check = 0i64;
    for round in 0..rounds {
        for log in &logs {
            let high = find_high_access_employees(log);
            found += high.len();
            let letters_in: i64 = high.iter().map(|h| h.len() as i64).sum();
            check = (check * 31 + letters_in + round) % 1000000007;
        }
    }
    println!("{count} logs of 100, {rounds} rounds: {found} names found, checksum {check}");
}
