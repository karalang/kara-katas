// LeetCode #3403 bench -- Rust: the star arm (the largest
// suffix by the two-pointer scan, cut to
// limit = n - num_friends + 1 letters) on 2000 random words
// from the LCG: length 4500..5000 over the full alphabet,
// num_friends = n / 2, so the cut is about half the word.
// The checksum folds in the sum of each answer's bytes.

fn answer_string(word: &[u8], num_friends: i64) -> &[u8] {
    let n = word.len() as i64;
    if num_friends == 1 {
        return word;
    }
    let limit = n - num_friends + 1;
    let (mut i, mut j, mut k) = (0i64, 1i64, 0i64);
    while j + k < n {
        if word[(i + k) as usize] == word[(j + k) as usize] {
            k += 1;
        } else if word[(i + k) as usize] < word[(j + k) as usize] {
            i = (i + k + 1).max(j);
            j = i + 1;
            k = 0;
        } else {
            j = j + k + 1;
            k = 0;
        }
    }
    &word[i as usize..(n.min(i + limit)) as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3403;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 4500 + next_random(&mut seed) % 501;
        let word: Vec<u8> = (0..n)
            .map(|_| b'a' + (next_random(&mut seed) % 26) as u8)
            .collect();
        let ans = answer_string(&word, n / 2);
        let got: i64 = ans.iter().map(|&b| b as i64).sum();
        check = (check * 131 + got) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
