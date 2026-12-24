// LeetCode #3501 bench -- Rust: the star arm
// (zero groups plus a sparse table over adjacent
// pair sums; edge pairs scored with clipped
// lengths, interior pairs by O(1) range-max) on
// 50 random cases of length 10000 with 10000
// random queries each, from the LCG (seed 3501:
// bits first, then l/r per query, stored as flat
// l, r pairs). Generation is inside the timed
// region. The checksum folds in every answer.

fn max_active_sections(s: &[u8], queries: &[i64]) -> i64 {
    let n = s.len();
    let mut ones: i64 = 0;
    let mut starts: Vec<i64> = Vec::new();
    let mut lens: Vec<i64> = Vec::new();
    let mut gid: Vec<i64> = vec![-1; n];
    for i in 0..n {
        if s[i] == b'1' {
            ones += 1;
        } else if i > 0 && s[i - 1] == b'0' {
            *lens.last_mut().unwrap() += 1;
        } else {
            starts.push(i as i64);
            lens.push(1);
        }
        gid[i] = starts.len() as i64 - 1;
    }
    let m = starts.len();
    let mut logs: Vec<usize> = vec![0; m + 1];
    for i in 2..m + 1 {
        logs[i] = logs[i / 2] + 1;
    }
    let mut st: Vec<Vec<i64>> = Vec::new();
    if m >= 2 {
        st.push((0..m - 1).map(|p| lens[p] + lens[p + 1]).collect());
        let mut k = 1;
        while (1 << k) <= m - 1 {
            let half = 1 << (k - 1);
            let mut next = vec![0i64; m - 1];
            for p in 0..m - (1 << k) {
                next[p] = st[k - 1][p].max(st[k - 1][p + half]);
            }
            st.push(next);
            k += 1;
        }
    }
    let mut check: i64 = 0;
    let mut qi = 0;
    while qi < queries.len() {
        let l = queries[qi];
        let r = queries[qi + 1];
        qi += 2;
        let gl = if s[l as usize] == b'0' {
            gid[l as usize]
        } else {
            gid[l as usize] + 1
        };
        let gr = gid[r as usize];
        let mut answer = ones;
        if gr - gl >= 1 {
            let (gl, gr) = (gl as usize, gr as usize);
            let left_len = if s[l as usize] == b'0' {
                starts[gl] + lens[gl] - l
            } else {
                lens[gl]
            };
            let right_len = if s[r as usize] == b'0' {
                r - starts[gr] + 1
            } else {
                lens[gr]
            };
            let mut gain = left_len
                + if gr == gl + 1 { right_len } else { lens[gl + 1] };
            if gr - 1 > gl {
                gain = gain.max(lens[gr - 1] + right_len);
            }
            let (lo, hi) = (gl as i64 + 1, gr as i64 - 2);
            if lo <= hi {
                let k = logs[(hi - lo + 1) as usize];
                gain = gain.max(
                    st[k][lo as usize]
                        .max(st[k][(hi - (1 << k) + 1) as usize]),
                );
            }
            answer = ones + gain;
        }
        check = (check * 131 + answer) % 1000000007;
    }
    check
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3501;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let s: Vec<u8> = (0..10000)
            .map(|_| {
                if next_random(&mut seed) % 2 == 0 {
                    b'0'
                } else {
                    b'1'
                }
            })
            .collect();
        let mut queries: Vec<i64> = Vec::new();
        for _q in 0..10000 {
            let l = next_random(&mut seed) % 10000;
            let r = l + next_random(&mut seed) % (10000 - l);
            queries.push(l);
            queries.push(r);
        }
        check = (check * 131 + max_active_sections(&s, &queries))
            % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
