// LeetCode #1977 bench: ten strings of 1500 digits from 1 to 3 drawn once;
// then 20 calls of the ★ arm, each on the string the checksum so far picks.

const MOD: i64 = 1000000007;

fn number_of_combinations(num: &str) -> i64 {
    // `lcp[i][j]`, the longest common prefix of the suffixes at `i` and `j`,
    // compares two pieces of one length in one step; `upto[j][len]` counts
    // the splits of the first `j` digits whose last piece has `len` digits
    // or fewer. A piece of `len` digits ending at `j` follows any shorter
    // piece, and one of the same length that is no larger
    let s = num.as_bytes();
    let n = s.len();
    let mut lcp = vec![vec![0i32; n + 1]; n + 1];
    for i in (0..n).rev() {
        for j in (i + 1..n).rev() {
            if s[i] == s[j] {
                lcp[i][j] = lcp[i + 1][j + 1] + 1;
            }
        }
    }
    let mut upto = vec![vec![0i64; n + 1]; n + 1];
    for j in 1..n + 1 {
        for len in 1..j + 1 {
            let i = j - len;
            let mut ways = 0;
            if s[i] != b'0' {
                if i == 0 {
                    ways = 1;
                } else {
                    ways = upto[i][(len - 1).min(i)];
                    if len <= i {
                        let k = i - len;
                        let same = lcp[k][i] as usize;
                        if same >= len || s[k + same] < s[i + same] {
                            ways = (ways + upto[i][len] - upto[i][len - 1] + MOD) % MOD;
                        }
                    }
                }
            }
            upto[j][len] = (upto[j][len - 1] + ways) % MOD;
        }
    }
    upto[n][n]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1977;
    let mut nums: Vec<String> = Vec::new();
    for _ in 0..10 {
        let mut s = String::new();
        for _ in 0..1500 {
            s.push((b'1' + (next_random(&mut seed) % 3) as u8) as char);
        }
        nums.push(s);
    }
    let mut check: i64 = 0;
    for _ in 0..20 {
        check = (check * 31 + number_of_combinations(&nums[(check % 10) as usize])) % MOD;
    }
    println!("20 calls: checksum {}", check);
}
