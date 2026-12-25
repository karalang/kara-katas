// Bench for LeetCode #3614: the
// star arm on 50 queries, each a
// string of 100000 operations
// generated in the loop from the
// LCG seeded 3614 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Each operation draws
// once: a '#' every 2000
// operations while the tracked
// result length is positive and
// at most 490000000000000 (so
// the length doubles 39
// times and ends near 9 * 10^14,
// huge but under the 10^15
// ceiling), otherwise a letter
// (draw % 10 < 6, the letter
// (draw / 10) % 26), a '*'
// (draw % 10 in 6..7) or a '%'
// (draw % 10 in 8..9), the
// tracked length updated as the
// result would be. Then k is
// four draws folded as
// k = (k * 32768 + draw) %
// 1000000000000000. Generation
// is inside the timed region for
// every implementation. The sink
// folds every answer's character
// code as check = (check * 131 +
// code) % 1000000007 and prints
// "50 cases: checksum N".

fn process_str_k(cs: &[u8], k: i64) -> u8 {
    let mut lens: Vec<i64> = vec![0];
    let mut len: i64 = 0;
    for &c in cs {
        if c == b'*' {
            if len > 0 {
                len -= 1;
            }
        } else if c == b'#' {
            if len > 500000000000000000 {
                len = 1000000000000000000;
            } else {
                len *= 2;
            }
        } else if c == b'%' {
        } else if len < 1000000000000000000 {
            len += 1;
        }
        lens.push(len);
    }
    if k < 0 || k >= lens[cs.len()] {
        return b'.';
    }
    let mut idx = k;
    let mut i = cs.len();
    while i > 0 {
        i -= 1;
        let c = cs[i];
        let prev = lens[i];
        if c == b'*' {
        } else if c == b'#' {
            if idx >= prev {
                idx -= prev;
            }
        } else if c == b'%' {
            idx = prev - 1 - idx;
        } else if idx == prev {
            return c;
        }
    }
    b'.'
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3614;
    let mut check: i64 = 0;
    for _q in 0..50 {
        let mut s: Vec<u8> =
            Vec::with_capacity(100000);
        let mut len: i64 = 0;
        for i in 0..100000 {
            let r = next_random(&mut state);
            if i % 2000 == 1999 && len > 0
                && len <= 490000000000000
            {
                s.push(b'#');
                len *= 2;
            } else if r % 10 < 6 {
                s.push(b'a'
                    + ((r / 10) % 26) as u8);
                len += 1;
            } else if r % 10 < 8 {
                s.push(b'*');
                if len > 0 {
                    len -= 1;
                }
            } else {
                s.push(b'%');
            }
        }
        let mut k: i64 = 0;
        for _j in 0..4 {
            k = (k * 32768
                + next_random(&mut state))
                % 1000000000000000;
        }
        check = (check * 131
            + process_str_k(&s, k) as i64)
            % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
