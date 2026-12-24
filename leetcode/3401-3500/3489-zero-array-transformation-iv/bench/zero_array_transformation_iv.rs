// LeetCode #3489 bench -- Rust: the star arm (one
// subset-sum bitset per index, bits |= bits << val
// per covering query, first prefix whose target
// bits are all set) on 200 random instances of
// n = 10 values in 900..=1000 with q = 1000 queries
// (l in 0..2, r in 7..9, val in 1..=10;
// wide ranges so edge indices are covered often
// enough to reach values near 1000) from the LCG
// (seed 3489).
// Generation is inside the timed region. The
// checksum folds in each answer (plus one, for -1).

fn all_reached(nums: &[i64], bits: &[Vec<u64>]) -> bool {
    for (i, &target) in nums.iter().enumerate() {
        if (bits[i][(target / 64) as usize] >> (target % 64)) & 1 == 0 {
            return false;
        }
    }
    true
}

fn min_zero_array(nums: &[i64], queries: &[[i64; 3]]) -> i64 {
    let mut bits: Vec<Vec<u64>> = Vec::new();
    let mut words: Vec<usize> = Vec::new();
    for &target in nums {
        let w = ((target + 64) / 64) as usize;
        let mut row = vec![0u64; w];
        row[0] = 1;
        bits.push(row);
        words.push(w);
    }
    if all_reached(nums, &bits) {
        return 0;
    }
    for (qi, query) in queries.iter().enumerate() {
        let (l, r, val) = (query[0], query[1], query[2]);
        for i in l..=r {
            let i = i as usize;
            for w in (0..words[i]).rev() {
                let mut shifted = bits[i][w] << val;
                if w > 0 {
                    shifted |= bits[i][w - 1] >> (64 - val);
                }
                bits[i][w] |= shifted;
            }
            let excess = words[i] as i64 * 64 - (nums[i] + 1);
            if excess > 0 {
                bits[i][words[i] - 1] &= (1u64 << (64 - excess)) - 1;
            }
        }
        if all_reached(nums, &bits) {
            return qi as i64 + 1;
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3489;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..10 {
            nums.push(900 + next_random(&mut seed) % 101);
        }
        let mut queries: Vec<[i64; 3]> = Vec::new();
        for _i in 0..1000 {
            let l = next_random(&mut seed) % 3;
            let r = 7 + next_random(&mut seed) % 3;
            let val = 1 + next_random(&mut seed) % 10;
            queries.push([l, r, val]);
        }
        check = (check * 131 + min_zero_array(&nums, &queries) + 1)
            % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
