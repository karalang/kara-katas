// LeetCode #3545 bench -- Rust: the
// star arm (26-slot frequency array,
// nonzero frequencies sorted, smallest
// distinct - k summed) on 30000
// strings of length 1000 generated in
// the loop from the LCG (seed 3545):
// each character advances seed =
// (seed * 1103515245 + 12345) %
// 2147483648 and takes the letter
// (seed / 65536) % 26; case i is asked
// k = 1 + i % 26, so every k from 1 to
// 26 is exercised. Generation is
// inside the timed region. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007.

fn min_deletion(s: &str, k: i64) -> i64 {
    let mut counts = [0i64; 26];
    for c in s.chars() {
        counts[(c as i64 - 97) as usize] += 1;
    }
    let mut freqs: Vec<i64> = Vec::new();
    for i in 0..26 {
        if counts[i] > 0 {
            freqs.push(counts[i]);
        }
    }
    freqs.sort();
    let excess = freqs.len() as i64 - k;
    if excess <= 0 {
        return 0;
    }
    let mut ans: i64 = 0;
    for i in 0..excess {
        ans += freqs[i as usize];
    }
    ans
}

fn main() {
    let mut seed: i64 = 3545;
    let mut check: i64 = 0;
    for case in 0..30000i64 {
        let mut s = String::new();
        for _pos in 0..1000 {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            let pick = (seed / 65536) % 26;
            s.push((97 + pick) as u8 as char);
        }
        let got = min_deletion(&s, 1 + case % 26);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    println!("30000 strings: checksum {}", check);
}
