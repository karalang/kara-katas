// LeetCode #3399 bench -- Rust: the star arm (binary
// search the limit; a run of length L needs L / (m + 1)
// flips for m >= 2, and m == 1 costs the cheaper
// alternating pattern; runs from one chunk_by pass) on
// 200 binary strings of 20000 chars from the LCG, each
// next char flipping with probability 1/3 so runs average
// 3 long, numOps 0..1999. The checksum folds in each
// answer. Generation is inside the timed region.

fn min_length(s: &[u8], num_ops: i64) -> i64 {
    let n = s.len() as i64;
    if n == 0 {
        return 0;
    }
    let runs: Vec<i64> = s.chunk_by(|a, b| a == b)
        .map(|run| run.len() as i64).collect();
    let mut alt_flips: i64 = 0;
    for i in 0..s.len() {
        if (s[i] as i64 - 48) != (i as i64 % 2) {
            alt_flips += 1;
        }
    }
    if alt_flips > n - alt_flips {
        alt_flips = n - alt_flips;
    }
    let feasible = |limit: i64| -> bool {
        if limit == 1 {
            return alt_flips <= num_ops;
        }
        let mut needed: i64 = 0;
        for len in &runs {
            needed += len / (limit + 1);
            if needed > num_ops {
                return false;
            }
        }
        true
    };
    let (mut lo, mut hi) = (1i64, n);
    while lo < hi {
        let mid = (lo + hi) / 2;
        if feasible(mid) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3399;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let num_ops = next_random(&mut seed) % 2000;
        let mut bit = next_random(&mut seed) % 2;
        let mut s: Vec<u8> = Vec::with_capacity(20000);
        s.push(b'0' + bit as u8);
        for _ in 1..20000 {
            if next_random(&mut seed) % 3 == 0 {
                bit = 1 - bit;
            }
            s.push(b'0' + bit as u8);
        }
        check = (check * 131 + min_length(&s, num_ops))
            % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
