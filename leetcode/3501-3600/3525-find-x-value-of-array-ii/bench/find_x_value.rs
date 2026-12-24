// LeetCode #3525 bench -- Rust: the star
// arm (iterative segment tree over
// residues, node = segment product mod k
// plus per-residue prefix counts) on 20
// rounds of n = 50000, k = 5, 20000
// queries (the constraint maximum) with
// values in 1..=1000 from the LCG (seed
// 3525). Per round generation draws the
// array first, then per query index,
// value, start, x; generation is inside
// the timed region. The checksum folds in
// every query answer.

fn merge_nodes(
    lp: i64,
    lc: &[i64; 5],
    rp: i64,
    rc: &[i64; 5],
    k: i64,
) -> (i64, [i64; 5]) {
    let mut c = *lc;
    for r in 0..k {
        c[((lp * r) % k) as usize] += rc[r as usize];
    }
    ((lp * rp) % k, c)
}

fn find_x_value(nums: &[i64], k: i64, queries: &[i64]) -> Vec<i64> {
    let n = nums.len();
    let mut ans: Vec<i64> = Vec::new();
    let mut size: usize = 1;
    while size < n {
        size *= 2;
    }
    let mut prod = vec![1 % k; 2 * size];
    let mut cnt = vec![[0i64; 5]; 2 * size];
    for i in 0..n {
        let v = nums[i] % k;
        prod[size + i] = v;
        cnt[size + i][v as usize] = 1;
    }
    for node in (1..size).rev() {
        let (p, c) = merge_nodes(
            prod[2 * node],
            &cnt[2 * node],
            prod[2 * node + 1],
            &cnt[2 * node + 1],
            k,
        );
        prod[node] = p;
        cnt[node] = c;
    }
    let mut qi = 0usize;
    while qi < queries.len() {
        let index = queries[qi] as usize;
        let value = queries[qi + 1];
        let start = queries[qi + 2] as usize;
        let x = queries[qi + 3] as usize;
        qi += 4;
        let leaf = size + index;
        let v = value % k;
        prod[leaf] = v;
        cnt[leaf] = [0; 5];
        cnt[leaf][v as usize] = 1;
        let mut up = leaf / 2;
        while up >= 1 {
            let (p, c) = merge_nodes(
                prod[2 * up],
                &cnt[2 * up],
                prod[2 * up + 1],
                &cnt[2 * up + 1],
                k,
            );
            prod[up] = p;
            cnt[up] = c;
            up /= 2;
        }
        let mut left_prod = 1 % k;
        let mut left_cnt = [0i64; 5];
        let mut right_prod = 1 % k;
        let mut right_cnt = [0i64; 5];
        let mut l = size + start;
        let mut r = size + n;
        while l < r {
            if l % 2 == 1 {
                let (p, c) = merge_nodes(
                    left_prod, &left_cnt, prod[l], &cnt[l], k,
                );
                left_prod = p;
                left_cnt = c;
                l += 1;
            }
            if r % 2 == 1 {
                r -= 1;
                let (p, c) = merge_nodes(
                    prod[r], &cnt[r], right_prod, &right_cnt, k,
                );
                right_prod = p;
                right_cnt = c;
            }
            l /= 2;
            r /= 2;
        }
        let (_p, c) =
            merge_nodes(left_prod, &left_cnt, right_prod, &right_cnt, k);
        ans.push(c[x]);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3525;
    let mut check: i64 = 0;
    for _round in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..50000 {
            nums.push(1 + next_random(&mut seed) % 1000);
        }
        let mut queries: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            queries.push(next_random(&mut seed) % 50000);
            queries.push(1 + next_random(&mut seed) % 1000);
            queries.push(next_random(&mut seed) % 50000);
            queries.push(next_random(&mut seed) % 5);
        }
        let ans = find_x_value(&nums, 5, &queries);
        for a in ans.iter() {
            check = (check * 131 + *a) % 1000000007;
        }
    }
    println!("20 rounds: checksum {}", check);
}
