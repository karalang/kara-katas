// Bench for LeetCode #3735: the star
// arm on 200 cases generated in the
// loop, each a string of length 1000
// over 'a'..'z' from the LCG seeded
// 3735 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Generation is inside the timed region
// for every implementation. The sink
// folds each answer string with fold_str
// (fold(check, len), then fold(acc, code)
// per character, fold(c, v) = (c * 131 +
// v) % 1000000007) and prints "200
// cases: checksum N".

struct CandHash {
    spref: Vec<u64>,
    tpref: Vec<u64>,
    pow: Vec<u64>,
}

fn hash_prefix(chars: &[u8]) -> Vec<u64> {
    let mut pref: Vec<u64> = vec![0];
    for ch in chars.iter() {
        let next = pref[pref.len() - 1]
            .wrapping_mul(131)
            .wrapping_add(*ch as u64 - 96);
        pref.push(next);
    }
    pref
}

fn seg_hash(h: &CandHash, src: usize,
        start: usize, len: usize) -> u64 {
    if src == 0 {
        h.spref[start + len].wrapping_sub(
            h.spref[start]
                .wrapping_mul(h.pow[len]))
    } else {
        h.tpref[start + len].wrapping_sub(
            h.tpref[start]
                .wrapping_mul(h.pow[len]))
    }
}

fn cand_segments(kind: usize, param: usize,
        n: usize)
        -> (usize, usize, usize,
            usize, usize, usize) {
    if kind == 0 {
        (1, n - param, param,
            0, param, n - param)
    } else {
        (0, 0, param, 1, 0, n - param)
    }
}

fn cand_hash(h: &CandHash, kind: usize,
        param: usize, n: usize,
        total: usize) -> u64 {
    let seg = cand_segments(kind, param, n);
    if total <= seg.2 {
        seg_hash(h, seg.0, seg.1, total)
    } else {
        seg_hash(h, seg.0, seg.1, seg.2)
            .wrapping_mul(h.pow[total - seg.2])
            .wrapping_add(seg_hash(h, seg.3,
                seg.4, total - seg.2))
    }
}

fn cand_char(sc: &[u8], tc: &[u8],
        kind: usize, param: usize,
        n: usize, pos: usize) -> u8 {
    let seg = cand_segments(kind, param, n);
    if pos < seg.2 {
        if seg.0 == 0 {
            sc[seg.1 + pos]
        } else {
            tc[seg.1 + pos]
        }
    } else if seg.3 == 0 {
        sc[seg.4 + pos - seg.2]
    } else {
        tc[seg.4 + pos - seg.2]
    }
}

fn cand_less(h: &CandHash, sc: &[u8],
        tc: &[u8], kind: usize,
        param: usize, best_kind: usize,
        best_param: usize, n: usize) -> bool {
    let mut lo: usize = 0;
    let mut hi: usize = n;
    while lo < hi {
        let mid = (lo + hi + 1) / 2;
        if cand_hash(h, kind, param, n, mid)
                == cand_hash(h, best_kind,
                    best_param, n, mid) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    if lo == n {
        return false;
    }
    cand_char(sc, tc, kind, param, n, lo)
        < cand_char(sc, tc, best_kind,
            best_param, n, lo)
}

fn lex_smallest(s: &[u8]) -> Vec<u8> {
    let n = s.len();
    if n == 0 {
        return Vec::new();
    }
    let mut tc: Vec<u8> = Vec::new();
    for back in 0..n {
        tc.push(s[n - 1 - back]);
    }
    let mut pow: Vec<u64> = vec![1];
    for _t in 0..n {
        pow.push(pow[pow.len() - 1]
            .wrapping_mul(131));
    }
    let h = CandHash {
        spref: hash_prefix(s),
        tpref: hash_prefix(&tc),
        pow,
    };
    let mut best_kind: usize = 0;
    let mut best_param: usize = 1;
    for k in 1..n + 1 {
        if cand_less(&h, s, &tc, 0, k,
                best_kind, best_param, n) {
            best_kind = 0;
            best_param = k;
        }
    }
    for p in 0..n {
        if cand_less(&h, s, &tc, 1, p,
                best_kind, best_param, n) {
            best_kind = 1;
            best_param = p;
        }
    }
    let seg = cand_segments(best_kind,
        best_param, n);
    let mut out: Vec<u8> = Vec::new();
    for i in 0..seg.2 {
        if seg.0 == 0 {
            out.push(s[seg.1 + i]);
        } else {
            out.push(tc[seg.1 + i]);
        }
    }
    for i in 0..seg.5 {
        if seg.3 == 0 {
            out.push(s[seg.4 + i]);
        } else {
            out.push(tc[seg.4 + i]);
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn gen_string(len: usize, seed: &mut i64)
        -> Vec<u8> {
    let mut s: Vec<u8> = Vec::new();
    for _t in 0..len {
        let k = next_random(seed) % 26;
        s.push(b'a' + k as u8);
    }
    s
}

fn main() {
    let mut seed: i64 = 3735;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let s = gen_string(1000, &mut seed);
        let ans = lex_smallest(&s);
        check = (check * 131
            + ans.len() as i64) % 1000000007;
        for ch in ans.iter() {
            check = (check * 131 + *ch as i64)
                % 1000000007;
        }
    }
    println!("200 cases: checksum {}", check);
}
