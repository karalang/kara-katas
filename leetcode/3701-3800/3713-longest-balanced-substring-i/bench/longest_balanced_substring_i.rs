// Bench for LeetCode #3713: the star arm
// on 120 cases generated in the loop, each a
// 320-character string over 'a'..'f' from
// the LCG seeded 3713 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536), continuing across cases.
// Each case expands from every left edge
// keeping frequencies, distinct count and
// maximum frequency; generation is inside
// the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "120 cases: checksum N".
//

fn longest_balanced(s: &str) -> i64 {
    let cs: Vec<char> = s.chars().collect();
    let n = cs.len();
    let mut best: i64 = 0;
    for i in 0..n {
        let mut freq = [0i64; 26];
        let mut distinct: i64 = 0;
        let mut max_freq: i64 = 0;
        for j in i..n {
            let c = (cs[j] as i64 - 97) as usize;
            if freq[c] == 0 {
                distinct += 1;
            }
            freq[c] += 1;
            if freq[c] > max_freq {
                max_freq = freq[c];
            }
            let len = (j - i + 1) as i64;
            if max_freq * distinct == len
                    && len > best {
                best = len;
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let letters: Vec<char> =
        "abcdefghijklmnopqrstuvwxyz"
            .chars().collect();
    let mut seed: i64 = 3713;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let mut s = String::new();
        for _t in 0..320 {
            let k = (next_random(&mut seed) % 6)
                as usize;
            s.push(letters[k]);
        }
        check = (check * 131
            + longest_balanced(&s)) % 1000000007;
    }
    println!("120 cases: checksum {}", check);
}
