// LeetCode #3042: Count Prefix and Suffix Pairs I -- the bench twin of
// pairs.kara: every pair i < j tried, counted when words[i] both starts
// and ends words[j].
fn count_prefix_suffix_pairs(words: &Vec<String>) -> i64 {
    let mut count = 0;
    for j in 0..words.len() {
        for i in 0..j {
            if words[j].starts_with(words[i].as_str()) && words[j].ends_with(words[i].as_str()) {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (4000, 50, 25i64);
    let mut seed = 3042;
    let mut cases: Vec<Vec<String>> = Vec::new();
    for _ in 0..count {
        let mut words: Vec<String> = Vec::new();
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
