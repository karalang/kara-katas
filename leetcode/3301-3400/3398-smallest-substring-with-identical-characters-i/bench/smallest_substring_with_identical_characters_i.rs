// LeetCode #3398 bench -- Rust: the star arm (binary
// search the answer; a run of length L costs L / (k + 1)
// flips for k > 1, and k = 1 costs the smaller alternating
// mismatch count) on 200 random binary strings from the
// LCG: 20000..25000 bits, one eighth of them '1' so runs
// are long, with numOps = n / 20. The checksum folds in
// each answer. Generation is inside the timed region.

fn flips_needed(bits: &[u8], k: i64, cap: i64) -> i64 {
    if k == 1 {
        let mut mismatches: i64 = 0;
        for (i, &bit) in bits.iter().enumerate() {
            if bit as i64 != (i % 2) as i64 {
                mismatches += 1;
            }
        }
        let other = bits.len() as i64 - mismatches;
        return mismatches.min(other);
    }
    let mut total: i64 = 0;
    let mut run: i64 = 0;
    let mut prev: i64 = -1;
    for &b in bits {
        let bit = b as i64;
        if bit == prev {
            run += 1;
        } else {
            total += run / (k + 1);
            if total > cap {
                return total;
            }
            prev = bit;
            run = 1;
        }
    }
    total + run / (k + 1)
}

fn min_length(bits: &[u8], num_ops: i64) -> i64 {
    let n = bits.len() as i64;
    if n == 0 {
        return 0;
    }
    let (mut lo, mut hi) = (1i64, n);
    while lo < hi {
        let mid = lo + (hi - lo) / 2;
        if flips_needed(bits, mid, num_ops) <= num_ops {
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
    let mut seed: i64 = 3398;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let n = 20000 + next_random(&mut seed) % 5001;
        let mut bits: Vec<u8> = Vec::with_capacity(n as usize);
        for _ in 0..n {
            bits.push(if next_random(&mut seed) % 8 == 0 { 1 } else { 0 });
        }
        check = (check * 131 + min_length(&bits, n / 20)) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
