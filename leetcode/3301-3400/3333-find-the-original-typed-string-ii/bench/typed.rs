// LeetCode #3333 -- the bench in Rust, the ★ arm: the word cut into runs
// of one letter; the product of the run lengths, less the choices
// shorter than `k`, counted by a table of the letters past one per run,
// read from prefix sums.

const MOD: i64 = 1000000007;

fn possible_string_count(word: &String, k: i64) -> i64 {
    let bytes = word.as_bytes();
    let mut runs: Vec<i64> = Vec::new();
    let mut length = 1;
    for i in 1..bytes.len() {
        if bytes[i] == bytes[i - 1] {
            length += 1;
        } else {
            runs.push(length);
            length = 1;
        }
    }
    runs.push(length);
    let mut total: i64 = 1;
    for &r in &runs {
        total = total * r % MOD;
    }
    let m = runs.len() as i64;
    if m >= k {
        return total;
    }
    let room = (k - m) as usize;
    let mut ways: Vec<i64> = vec![0; room];
    ways[0] = 1;
    for &r in &runs {
        let mut prefix: Vec<i64> = vec![0; room + 1];
        for j in 0..room {
            prefix[j + 1] = (prefix[j] + ways[j]) % MOD;
        }
        for j in 0..room {
            let low = 0.max(j as i64 - r + 1) as usize;
            ways[j] = (prefix[j + 1] - prefix[low] + MOD) % MOD;
        }
    }
    let short = ways.iter().fold(0, |sum, &w| (sum + w) % MOD);
    (total - short + MOD) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_runs(seed: &mut i64, runs: i64, longest: i64) -> String {
    let letters = "abcdefghijklmnopqrstuvwxyz";
    let mut parts: Vec<String> = Vec::new();
    let mut last = 0;
    for _ in 0..runs {
        let at = (last + 1 + next_random(seed) % 25) % 26;
        let count = 1 + next_random(seed) % longest;
        parts.push(letters[at as usize..at as usize + 1].repeat(count as usize));
        last = at;
    }
    parts.join("")
}

fn main() {
    // 36 words of up to 500000 letters, the constraints' most, with `k`
    // 2000, the most, all drawn before any is answered: 20 to 1999 runs,
    // each of 1 to 500000 / runs letters
    let mut seed: i64 = 3333;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..36 {
        let runs = 20 + next_random(&mut seed) % 1980;
        words.push(random_runs(&mut seed, runs, 500000 / runs));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for word in &words {
        let count = possible_string_count(word, 2000);
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    println!("{} words of up to 500000 letters: sum {}, checksum {}", words.len(), total, check);
}
