// LeetCode #3389 bench -- mirrors good.kara: every letter ends at 0 or at
// a common count t; for each t, the letters walked in order, a letter
// short of t able to take the excess of the letter before it at the
// larger of the two, not their sum.

fn make_string_good(s: String) -> i64 {
    let mut counts = [0i64; 26];
    for b in s.bytes() {
        counts[(b - b'a') as usize] += 1;
    }
    let top = *counts.iter().max().unwrap();
    let mut best = i64::MAX;
    for t in 1..top + 1 {
        let (mut two_back, mut one_back) = (0i64, 0i64);
        for i in 0..26 {
            let x = counts[i];
            let alone = if x >= t { x - t } else { x.min(t - x) };
            let mut here = one_back + alone;
            if i > 0 && x < t {
                let p = counts[i - 1];
                let excess = if p >= t { p - t } else { p };
                here = here.min(two_back + excess.max(t - x));
            }
            two_back = one_back;
            one_back = here;
        }
        best = best.min(one_back);
    }
    best
}

// ---- the bench --------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 2 * 10^4 letters, the constraints' most, from the first 4, drawn
    // once; then 200 rounds, the r-th setting one letter anew and
    // answering again
    let mut seed = 3389;
    let n = 20000;
    let mut letters: Vec<char> = (0..n).map(|_| (b'a' + (next_random(&mut seed) % 4) as u8) as char).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..200 {
        letters[r * 7919 % n] = (b'a' + (next_random(&mut seed) % 4) as u8) as char;
        let got = make_string_good(letters.iter().collect());
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("200 rounds over 20000 letters: sum {}, checksum {}", total, check);
}
