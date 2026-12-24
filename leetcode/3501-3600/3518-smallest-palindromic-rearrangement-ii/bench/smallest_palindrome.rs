// LeetCode #3518 bench -- Rust: the star
// arm (left-to-right rank walk over the
// half multiset, distinct-permutation
// counts capped at k + 1) on one length-
// 10000 palindrome -- 5000 half letters in
// a..z from the LCG (seed 3518), mirrored
// -- queried 300 times with k in
// 1..=1000000 drawn from the same LCG
// stream. Generation is inside the timed
// region; the 300 queries dominate it. The
// checksum folds in the last 64 bytes of
// each answer's first half, where the
// rank actually changes the answer (the
// prefix is the sorted half until the
// remaining permutations drop below k).

fn count_permutations(half: &[i64; 26], rem: i64,
        cap: i64) -> i64 {
    let mut ways: i64 = 1;
    let mut left = rem;
    for c in 0..26 {
        let cnt = half[c];
        if cnt > 0 {
            let take = cnt.min(left - cnt);
            let mut comb: i64 = 1;
            for step in 1..take + 1 {
                comb = comb * (left - step + 1)
                    / step;
                if comb >= cap {
                    return cap;
                }
            }
            ways = ways * comb;
            if ways >= cap {
                return cap;
            }
            left -= cnt;
        }
    }
    ways
}

fn smallest_palindrome(s: &[u8], k: i64) -> Vec<u8> {
    if k < 1 {
        return Vec::new();
    }
    let mut freq = [0i64; 26];
    for &ch in s {
        freq[(ch - b'a') as usize] += 1;
    }
    let mut half = [0i64; 26];
    let mut half_len: i64 = 0;
    let mut mid: i64 = -1;
    let mut odd: i64 = 0;
    for c in 0..26 {
        half[c] = freq[c] / 2;
        half_len += half[c];
        if freq[c] % 2 == 1 {
            odd += 1;
            mid = c as i64;
        }
    }
    if odd > 1 {
        return Vec::new();
    }
    let cap = k + 1;
    if count_permutations(&half, half_len, cap) < k {
        return Vec::new();
    }
    let mut rank = k;
    let mut rem = half_len;
    let mut chosen: Vec<i64> = Vec::new();
    for _pos in 0..half_len {
        for c in 0..26 {
            if half[c] > 0 {
                half[c] -= 1;
                let ways = count_permutations(
                    &half, rem - 1, cap);
                if ways >= rank {
                    chosen.push(c as i64);
                    break;
                }
                rank -= ways;
                half[c] += 1;
            }
        }
        rem -= 1;
    }
    let mut out: Vec<u8> = Vec::new();
    for &c in &chosen {
        out.push(b'a' + c as u8);
    }
    if mid >= 0 {
        out.push(b'a' + mid as u8);
    }
    for &c in chosen.iter().rev() {
        out.push(b'a' + c as u8);
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3518;
    let mut half: Vec<i64> = Vec::new();
    for _i in 0..5000 {
        half.push(next_random(&mut seed) % 26);
    }
    let mut s: Vec<u8> = Vec::new();
    for &c in &half {
        s.push(b'a' + c as u8);
    }
    for &c in half.iter().rev() {
        s.push(b'a' + c as u8);
    }
    let mut check: i64 = 0;
    for _q in 0..300 {
        let k = 1 + next_random(&mut seed) % 1000000;
        let ans = smallest_palindrome(&s, k);
        if ans.is_empty() {
            check = (check * 131) % 1000000007;
        } else {
            for j in 4936..5000 {
                check = (check * 131
                    + ans[j] as i64) % 1000000007;
            }
        }
    }
    println!("300 queries: checksum {}", check);
}
