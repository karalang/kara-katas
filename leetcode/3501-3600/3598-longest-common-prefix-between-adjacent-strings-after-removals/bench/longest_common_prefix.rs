// Bench for LeetCode #3598: the star arm
// (prefix/suffix maxima of the adjacent
// LCPs plus the bridge pair) on 4000 cases
// generated in the loop. Each case draws
// from the LCG seeded 3598 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536 -- first
// n uniform in 48..79, then a 24-letter
// base over 'a'..'d'; each word is a prefix
// of the base truncated to 8..23 letters
// plus a random suffix of 4..15 letters
// over 'a'..'d', so adjacent and bridge
// pairs share long prefixes and the LCP
// scans do real work. Generation is inside
// the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans + 1)
// % 1000000007 and prints "4000 cases:
// checksum N".

fn lcp_len(a: &[u8], b: &[u8]) -> i64 {
    let mut k = 0usize;
    while k < a.len() && k < b.len()
            && a[k] == b[k] {
        k += 1;
    }
    k as i64
}

fn longest_common_prefix(
        words: &[String]) -> Vec<i64> {
    let n = words.len();
    if n <= 1 {
        return vec![0; n];
    }
    let m = n - 1;
    let mut adj: Vec<i64> = Vec::new();
    for i in 0..m {
        adj.push(lcp_len(words[i].as_bytes(),
            words[i + 1].as_bytes()));
    }
    let mut pref = vec![0i64; m];
    let mut cur: i64 = 0;
    for i in 0..m {
        cur = cur.max(adj[i]);
        pref[i] = cur;
    }
    let mut suff = vec![0i64; m];
    cur = 0;
    for i in (0..m).rev() {
        cur = cur.max(adj[i]);
        suff[i] = cur;
    }
    let mut ans = vec![0i64; n];
    for i in 0..n {
        let mut best: i64 = 0;
        if i >= 2 {
            best = best.max(pref[i - 2]);
        }
        if i + 1 < m {
            best = best.max(suff[i + 1]);
        }
        if i > 0 && i < n - 1 {
            best = best.max(lcp_len(
                words[i - 1].as_bytes(),
                words[i + 1].as_bytes()));
        }
        ans[i] = best;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3598;
    let mut check: i64 = 0;
    for _case in 0..4000 {
        let n = 48 + next_random(&mut seed) % 32;
        let mut base: Vec<u8> = Vec::new();
        for _j in 0..24 {
            let pick = next_random(&mut seed) % 4;
            base.push((97 + pick) as u8);
        }
        let mut words: Vec<String> = Vec::new();
        for _i in 0..n {
            let plen = 8
                + next_random(&mut seed) % 16;
            let slen = 4
                + next_random(&mut seed) % 12;
            let mut w = String::new();
            for j in 0..plen {
                w.push(base[j as usize] as char);
            }
            for _j in 0..slen {
                let pick =
                    next_random(&mut seed) % 4;
                w.push((97 + pick) as u8 as char);
            }
            words.push(w);
        }
        let ans = longest_common_prefix(&words);
        for v in ans {
            check = (check * 131 + v + 1)
                % 1000000007;
        }
    }
    println!("4000 cases: checksum {}", check);
}
