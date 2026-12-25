// LeetCode #3557 bench -- Rust: the
// star arm (greedy by earliest finish,
// first occurrence since the last cut,
// reset on taking a substring) on 3000
// lowercase strings of length 2000
// generated in the loop from the LCG
// (seed 3557), each letter uniform in
// a..z. Generation is inside the timed
// region: 6000000 letters per run. The
// checksum folds in every answer as
// check = (check * 131 + got %
// 1000000007 + 1) % 1000000007.

fn max_substrings(word: &str) -> i64 {
    let bytes = word.as_bytes();
    let mut first: [i64; 26] = [-1; 26];
    let mut count: i64 = 0;
    for i in 0..bytes.len() {
        let c = (bytes[i] - b'a') as usize;
        if first[c] != -1
            && first[c] <= i as i64 - 3
        {
            count += 1;
            first.fill(-1);
        } else if first[c] == -1 {
            first[c] = i as i64;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3557;
    let mut check: i64 = 0;
    for _case in 0..3000 {
        let mut s = String::new();
        for _i in 0..2000 {
            let d = next_random(&mut seed) % 26;
            s.push((b'a' + d as u8) as char);
        }
        let got = max_substrings(&s);
        check = (check * 131
            + got % 1000000007 + 1)
            % 1000000007;
    }
    println!("3000 cases: checksum {}", check);
}
