// LeetCode #3412 bench -- Rust: the star arm (one stack of
// unmatched indices per letter; the closest unmatched
// mirror is the top of the mirror letter's stack) on 100
// queries from the LCG, each of length 100000 (the
// constraint maximum) over the full alphabet. The
// checksum folds in each answer.

fn find_mirror_score(s: &[u8]) -> i64 {
    let mut stacks: Vec<Vec<i64>> = vec![Vec::new(); 26];
    let mut score: i64 = 0;
    for (i, &ch) in s.iter().enumerate() {
        let c = (ch - b'a') as usize;
        match stacks[25 - c].pop() {
            Some(j) => score += i as i64 - j,
            None => stacks[c].push(i as i64),
        }
    }
    score
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3412;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let s: Vec<u8> = (0..100000)
            .map(|_| b'a' + (next_random(&mut seed) % 26) as u8)
            .collect();
        check = (check * 131 + find_mirror_score(&s)) % 1000000007;
    }
    println!("100 queries: checksum {}", check);
}
