// LeetCode #3035: Maximum Palindromes After Operations -- the bench twin
// of palindromes.kara: the pairs among all the letters counted once,
// then the words taken shortest first, each needing half its length in
// pairs, while the pairs last.
fn max_palindromes_after_operations(words: &Vec<String>) -> i64 {
    let mut counts = [0i64; 26];
    for w in words.iter() {
        for b in w.bytes() {
            counts[(b - b'a') as usize] += 1;
        }
    }
    let mut pairs = 0;
    for c in counts.iter() {
        pairs += c / 2;
    }
    let mut lengths: Vec<i64> = words.iter().map(|w| w.len() as i64).collect();
    lengths.sort();
    let mut answer = 0;
    for &len in lengths.iter() {
        if pairs < len / 2 {
            break;
        }
        pairs -= len / 2;
        answer += 1;
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (1000, 100, 50i64);
    let alphabet = b"abcdefghijklmnopqrstuvwxyz";
    let mut seed = 3035;
    let mut cases: Vec<Vec<String>> = Vec::new();
    for _ in 0..count {
        let letters = [2, 26][(next_random(&mut seed) % 2) as usize];
        let mut words: Vec<String> = Vec::new();
        for _ in 0..size {
            let len = 1 + next_random(&mut seed) % 100;
            let mut w = String::new();
            for _ in 0..len {
                let k = (next_random(&mut seed) % letters) as usize;
                w.push(alphabet[k] as char);
            }
            words.push(w);
        }
        cases.push(words);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for words in cases.iter() {
            check = (check * 31 + max_palindromes_after_operations(words) + round) % 1000000007;
        }
    }
    println!("{} lists of {} words, {} rounds: checksum {}", count, size, rounds, check);
}
