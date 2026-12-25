// LeetCode #3569 bench -- Rust: the
// star arm (sieve, per-prime occurrence
// sets, lazy segment tree over split
// positions with range-add and root
// maximum; each answer is the distinct
// prime count plus the largest number
// of prime intervals [first, last)
// covering one split position) on 20
// cases of n = 20000 and q = 20000
// generated in the loop from the LCG
// (seed 3569, continuing across cases):
// each value combines two draws as (hi
// * 32768 + lo) % 100000 + 1, and each
// query is an index draw modulo 20000
// followed by a value drawn the same
// way. Generation is inside the timed
// region for every implementation, and
// so is the sieve and occurrence-set
// build inside maximum_count, which
// runs once per case. The sink folds
// every answer as check = (check * 131
// + got) % 1000000007.
use std::collections::BTreeSet;

fn sieve(maxv: i64) -> Vec<bool> {
    let mut is_prime =
        vec![true; (maxv + 1) as usize];
    is_prime[0] = false;
    if maxv >= 1 {
        is_prime[1] = false;
    }
    let mut i: i64 = 2;
    while i * i <= maxv {
        if is_prime[i as usize] {
            let mut j = i * i;
            while j <= maxv {
                is_prime[j as usize] = false;
                j += i;
            }
        }
        i += 1;
    }
    is_prime
}

fn seg_add(mx: &mut [i64], lz: &mut [i64],
        node: i64, lo: i64, hi: i64,
        ql: i64, qr: i64, delta: i64) {
    if qr <= lo || hi <= ql {
        return;
    }
    if ql <= lo && hi <= qr {
        mx[node as usize] += delta;
        lz[node as usize] += delta;
        return;
    }
    let mid = (lo + hi) / 2;
    seg_add(mx, lz, node * 2, lo, mid,
        ql, qr, delta);
    seg_add(mx, lz, node * 2 + 1, mid, hi,
        ql, qr, delta);
    let left = mx[(node * 2) as usize];
    let right = mx[(node * 2 + 1) as usize];
    mx[node as usize] =
        left.max(right) + lz[node as usize];
}

fn bump(occ: &[BTreeSet<i64>],
        mx: &mut [i64], lz: &mut [i64],
        splits: i64, value: i64,
        delta: i64) {
    let set = &occ[value as usize];
    if set.len() >= 2 {
        let first = *set.iter().next().unwrap();
        let last =
            *set.iter().next_back().unwrap();
        if first < last {
            seg_add(mx, lz, 1, 0, splits,
                first, last, delta);
        }
    }
}

fn maximum_count(nums: &[i64],
        queries: &[[i64; 2]]) -> Vec<i64> {
    let n = nums.len() as i64;
    if n <= 1 {
        return vec![0; queries.len()];
    }
    let mut a: Vec<i64> = nums.to_vec();
    let mut maxv: i64 = 2;
    for &x in &a {
        if x > maxv {
            maxv = x;
        }
    }
    for q in queries {
        if q[1] > maxv {
            maxv = q[1];
        }
    }
    let is_prime = sieve(maxv);
    let mut occ: Vec<BTreeSet<i64>> =
        (0..=maxv).map(|_| BTreeSet::new())
            .collect();
    for i in 0..n {
        let x = a[i as usize];
        if x >= 2 && is_prime[x as usize] {
            occ[x as usize].insert(i);
        }
    }
    let splits = n - 1;
    let mut mx =
        vec![0i64; (4 * splits + 4) as usize];
    let mut lz =
        vec![0i64; (4 * splits + 4) as usize];
    let mut distinct: i64 = 0;
    for v in 2..=maxv {
        if is_prime[v as usize]
                && !occ[v as usize].is_empty() {
            distinct += 1;
            bump(&occ, &mut mx, &mut lz,
                splits, v, 1);
        }
    }
    let mut ans: Vec<i64> = Vec::new();
    for q in queries {
        let (idx, val) = (q[0], q[1]);
        let old = a[idx as usize];
        if old != val {
            if old >= 2
                    && is_prime[old as usize] {
                bump(&occ, &mut mx, &mut lz,
                    splits, old, -1);
                occ[old as usize].remove(&idx);
                if occ[old as usize].is_empty() {
                    distinct -= 1;
                } else {
                    bump(&occ, &mut mx, &mut lz,
                        splits, old, 1);
                }
            }
            a[idx as usize] = val;
            if val >= 2
                    && is_prime[val as usize] {
                if occ[val as usize].is_empty() {
                    distinct += 1;
                } else {
                    bump(&occ, &mut mx, &mut lz,
                        splits, val, -1);
                }
                occ[val as usize].insert(idx);
                bump(&occ, &mut mx, &mut lz,
                    splits, val, 1);
            }
        }
        ans.push(distinct + mx[1]);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn next_value(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    (hi * 32768 + lo) % 100000 + 1
}

fn main() {
    let mut seed: i64 = 3569;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            nums.push(next_value(&mut seed));
        }
        let mut queries: Vec<[i64; 2]> =
            Vec::new();
        for _i in 0..20000 {
            let idx =
                next_random(&mut seed) % 20000;
            queries.push([idx,
                next_value(&mut seed)]);
        }
        let ans = maximum_count(&nums,
            &queries);
        for got in ans {
            check = (check * 131 + got)
                % 1000000007;
        }
    }
    println!("20 cases: checksum {}", check);
}
