// LeetCode #3076 bench -- the ★ arm: each word's substrings by length,
// shortest first, and at the first length where any is found in no
// other word, the smallest of those.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shortest_substrings(arr: &[String]) -> Vec<String> {
    let mut answer: Vec<String> = Vec::new();
    for (i, word) in arr.iter().enumerate() {
        let mut found = String::new();
        for length in 1..=word.len() {
            for start in 0..=word.len() - length {
                let piece = word[start..start + length].to_string();
                let elsewhere = arr.iter().enumerate().any(|(j, other)| j != i && other.contains(piece.as_str()));
                if !elsewhere && (found.is_empty() || piece < found) {
                    found = piece;
                }
            }
            if !found.is_empty() {
                break;
            }
        }
        answer.push(found);
    }
    answer
}

fn main() {
    let (count, size, length, rounds) = (100, 100, 20, 3);
    let letters: Vec<char> = "abcd".chars().collect();
    let mut seed = 3076;
    let mut cases: Vec<Vec<String>> = Vec::new();
    for _ in 0..count {
        let mut arr: Vec<String> = Vec::new();
        for _ in 0..size {
            let word: String = (0..length).map(|_| letters[(next_random(&mut seed) % 4) as usize]).collect();
            arr.push(word);
        }
        cases.push(arr);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for arr in cases.iter() {
            for answer in shortest_substrings(arr).iter() {
                for b in answer.bytes() {
                    check = (check * 131 + b as i64) % 1000000007;
                }
                check = (check * 131 + 1 + round) % 1000000007;
            }
        }
    }
    println!("{} arrays of {} words of {} letters, {} rounds: checksum {}", count, size, length, rounds, check);
}
