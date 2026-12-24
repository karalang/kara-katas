// LeetCode #3509 bench -- Rust: the star arm
// (a DP over products whose states are bitsets
// of alternating sums, sentinel bucket for
// products over limit) on 60 random cases of
// 150 values in 0..=12 with k in -100..=100 and
// limit 5000 from the LCG (seed 3509; per case
// the 150 values are drawn first, then k).
// Generation is inside the timed region. The
// checksum folds in each answer + 1, so -1 and
// 0 fold differently.

fn max_product(nums: &[i64], k: i64, limit: i64) -> i64 {
    let n = nums.len() as i64;
    let bound = 12 * ((n + 1) / 2);
    if k > bound || k < -bound {
        return -1;
    }
    let sent = limit + 1;
    let words = ((2 * bound + 64) / 64) as usize;
    let mut dp = vec![0u64; (limit + 2) as usize * 2 * words];
    let mut reach = vec![false; (limit + 2) as usize];
    let mut products: Vec<i64> = Vec::new();
    let mut src0 = vec![0u64; words];
    let mut src1 = vec![0u64; words];
    for (i, &x) in nums.iter().enumerate() {
        let i = i as i64;
        // Sums after i + 1 elements lie within
        // span of 0, i.e. bit positions bound - span
        // to bound + span: only those words move.
        let span = 12 * ((i + 2) / 2);
        let lo = ((bound - span) / 64) as usize;
        let hi = ((bound + span) / 64) as usize;
        let mut pending: Vec<i64> = Vec::new();
        if x == 0 {
            for w in lo..=hi {
                src0[w] = 0;
                src1[w] = 0;
            }
            for &p in &products {
                let base = p as usize * 2 * words;
                for w in lo..=hi {
                    src0[w] |= dp[base + w];
                    src1[w] |= dp[base + words + w];
                }
            }
            for w in lo..=hi {
                dp[w] |= src1[w];
                dp[words + w] |= src0[w];
            }
            if !reach[0] {
                reach[0] = true;
                pending.push(0);
            }
        } else {
            for idx in (0..products.len()).rev() {
                let p = products[idx];
                let mut q = p * x;
                if q > limit {
                    q = sent;
                }
                let base = p as usize * 2 * words;
                for w in lo..=hi {
                    src0[w] = dp[base + w];
                    src1[w] = dp[base + words + w];
                }
                let dst = q as usize * 2 * words;
                for w in lo..=hi {
                    // par 0, take x: sum += x, par 1
                    let mut up = src0[w] << x;
                    if w > lo {
                        up |= src0[w - 1] >> (64 - x);
                    }
                    dp[dst + words + w] |= up;
                    // par 1, take x: sum -= x, par 0
                    let mut down = src1[w] >> x;
                    if w < hi {
                        down |= src1[w + 1] << (64 - x);
                    }
                    dp[dst + w] |= down;
                }
                if !reach[q as usize] {
                    reach[q as usize] = true;
                    pending.push(q);
                }
            }
        }
        // Start a fresh subsequence [x].
        let mut p0 = x;
        if p0 > limit {
            p0 = sent;
        }
        let pos = x + bound;
        let cell = (p0 * 2 + 1) as usize * words + (pos / 64) as usize;
        dp[cell] |= 1u64 << (pos % 64);
        if !reach[p0 as usize] {
            reach[p0 as usize] = true;
            pending.push(p0);
        }
        if !pending.is_empty() {
            products.extend(pending);
            products.sort();
        }
    }
    let pos = k + bound;
    let word = (pos / 64) as usize;
    let bit = 1u64 << (pos % 64);
    for p in (0..=limit).rev() {
        if reach[p as usize]
            && (dp[p as usize * 2 * words + word] & bit != 0
                || dp[(p * 2 + 1) as usize * words + word] & bit != 0)
        {
            return p;
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3509;
    let mut check: i64 = 0;
    for _case in 0..60 {
        let nums: Vec<i64> = (0..150)
            .map(|_| next_random(&mut seed) % 13)
            .collect();
        let k = next_random(&mut seed) % 201 - 100;
        let got = max_product(&nums, k, 5000);
        check = (check * 131 + (got + 1)) % 1000000007;
    }
    println!("60 random cases: checksum {}", check);
}
