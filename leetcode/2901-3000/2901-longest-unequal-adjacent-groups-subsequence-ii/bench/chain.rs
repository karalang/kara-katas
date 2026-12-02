// LeetCode #2901: Longest Unequal Adjacent Groups Subsequence II -- the
// bench's Rust mirror (see chain.kara).

fn one_apart(a: &[u8], b: &[u8]) -> bool {
    a.len() == b.len() && (0..a.len()).filter(|&k| a[k] != b[k]).count() == 1
}

fn get_words_in_longest_subsequence(words: &[String], groups: &[i64]) -> Vec<String> {
    let n = words.len();
    let bytes: Vec<Vec<u8>> = words.iter().map(|w| w.as_bytes().to_vec()).collect();
    let follows = |i: usize, j: usize| groups[i] != groups[j] && one_apart(&bytes[i], &bytes[j]);
    let mut longest = vec![1i64; n];
    for i in (0..n).rev() {
        for j in i + 1..n {
            if longest[j] + 1 > longest[i] && follows(i, j) {
                longest[i] = longest[j] + 1;
            }
        }
    }
    let mut at = 0;
    for i in 1..n {
        if longest[i] > longest[at] {
            at = i;
        }
    }
    let mut chosen = vec![words[at].clone()];
    while longest[at] > 1 {
        let mut next = at + 1;
        while !(longest[next] == longest[at] - 1 && follows(at, next)) {
            next += 1;
        }
        at = next;
        chosen.push(words[at].clone());
    }
    chosen
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (10, 10, 1000usize);
    let letters = b"abcd";
    let mut seed = 2901i64;
    let mut cases: Vec<(Vec<String>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let mut seen = vec![false; 3125];
        let mut words: Vec<String> = Vec::new();
        while words.len() < n {
            let size = 4 + next_random(&mut seed) % 2;
            let mut word = String::new();
            let mut code = 0usize;
            for _ in 0..size {
                let k = (next_random(&mut seed) % 4) as usize;
                word.push(letters[k] as char);
                code = code * 5 + k + 1;
            }
            if !seen[code] {
                seen[code] = true;
                words.push(word);
            }
        }
        let groups: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 4 + 1).collect();
        cases.push((words, groups));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for r in 0..rounds {
        for (words, groups) in cases.iter() {
            let chosen = get_words_in_longest_subsequence(words, groups);
            total += chosen.len() as i64;
            check = (check * 31 + chosen.len() as i64 + r) % 1000000007;
            for word in chosen.iter() {
                check = (check * 31 + *word.as_bytes().last().unwrap() as i64) % 1000000007;
            }
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: {total} words chosen, checksum {check}");
}
