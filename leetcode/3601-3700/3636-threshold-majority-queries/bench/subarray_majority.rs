// Bench for LeetCode #3636: the star
// arm on one array of n = 4000 values
// uniform in 1..32 and 20000 queries,
// generated in the loop from the LCG
// seeded 3636 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536. The 4000 values
// are drawn first, then each query
// draws l uniform in 0..1999, a length
// offset uniform in 0..999 giving r = l
// + 1000 + offset (so lengths are
// 1001..2000 and r <= 3998), and a
// threshold uniform in 1..64, in that
// order. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + got + 1) % 1000000007
// and prints "20000 cases: checksum N".
//

fn majority_compress(nums: &[i64])
    -> (Vec<i64>, Vec<i64>)
{
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut values: Vec<i64> = Vec::new();
    for v in sorted.iter() {
        if values.is_empty()
            || values[values.len() - 1] != *v
        {
            values.push(*v);
        }
    }
    let mut ids: Vec<i64> = Vec::new();
    for v in nums.iter() {
        let mut lo: i64 = 0;
        let mut hi = values.len() as i64;
        while lo < hi {
            let mid = (lo + hi) / 2;
            if values[mid as usize] < *v {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        ids.push(lo);
    }
    (values, ids)
}

fn majority_count(
    positions: &[Vec<i64>],
    id: i64,
    l: i64,
    r: i64,
) -> i64 {
    let pos = &positions[id as usize];
    let mut lo: i64 = 0;
    let mut hi = pos.len() as i64;
    while lo < hi {
        let mid = (lo + hi) / 2;
        if pos[mid as usize] < l {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    let first = lo;
    lo = first;
    hi = pos.len() as i64;
    while lo < hi {
        let mid = (lo + hi) / 2;
        if pos[mid as usize] <= r {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    lo - first
}

fn majority_consider(
    positions: &[Vec<i64>],
    id: i64,
    l: i64,
    r: i64,
    best_id: &mut i64,
    best_freq: &mut i64,
) {
    let freq = majority_count(positions, id, l, r);
    if freq > *best_freq
        || (freq == *best_freq
            && freq > 0
            && id < *best_id)
    {
        *best_id = id;
        *best_freq = freq;
    }
}

fn subarray_majority(
    nums: &[i64],
    queries: &[Vec<i64>],
) -> Vec<i64> {
    let n = nums.len() as i64;
    if n == 0 {
        return vec![-1; queries.len()];
    }
    let (values, ids) = majority_compress(nums);
    let m = values.len() as i64;
    let mut positions: Vec<Vec<i64>> =
        vec![Vec::new(); m as usize];
    for i in 0..n {
        positions[ids[i as usize] as usize].push(i);
    }
    let mut block: i64 = 1;
    while (block + 1) * (block + 1) <= n {
        block += 1;
    }
    let nb = (n + block - 1) / block;
    let mut block_best: Vec<i64> =
        vec![-1; (nb * nb) as usize];
    for i in 0..nb {
        let mut freq: Vec<i64> =
            vec![0; m as usize];
        let mut cur: i64 = -1;
        let mut cur_freq: i64 = 0;
        for j in i..nb {
            let start = j * block;
            let mut end = start + block;
            if end > n {
                end = n;
            }
            for p in start..end {
                let id = ids[p as usize];
                freq[id as usize] += 1;
                if freq[id as usize] > cur_freq
                    || (freq[id as usize]
                        == cur_freq
                        && id < cur)
                {
                    cur = id;
                    cur_freq = freq[id as usize];
                }
            }
            block_best[(i * nb + j) as usize] = cur;
        }
    }
    let mut seen: Vec<i64> = vec![0; m as usize];
    let mut mark: i64 = 0;
    let mut out: Vec<i64> = Vec::new();
    for q in queries.iter() {
        let l = q[0];
        let r = q[1];
        let threshold = q[2];
        mark += 1;
        let mut cand: Vec<i64> = Vec::new();
        let bl = l / block;
        let br = r / block;
        if bl == br {
            for p in l..r + 1 {
                let id = ids[p as usize];
                if seen[id as usize] != mark {
                    seen[id as usize] = mark;
                    cand.push(id);
                }
            }
        } else {
            let left_end = (bl + 1) * block;
            for p in l..left_end {
                let id = ids[p as usize];
                if seen[id as usize] != mark {
                    seen[id as usize] = mark;
                    cand.push(id);
                }
            }
            for p in br * block..r + 1 {
                let id = ids[p as usize];
                if seen[id as usize] != mark {
                    seen[id as usize] = mark;
                    cand.push(id);
                }
            }
            if br - bl >= 2 {
                let mid = block_best
                    [((bl + 1) * nb + (br - 1))
                        as usize];
                if seen[mid as usize] != mark {
                    seen[mid as usize] = mark;
                    cand.push(mid);
                }
            }
        }
        let mut best_id: i64 = -1;
        let mut best_freq: i64 = 0;
        for id in cand.iter() {
            majority_consider(
                &positions,
                *id,
                l,
                r,
                &mut best_id,
                &mut best_freq,
            );
        }
        if best_freq >= threshold && best_id >= 0 {
            out.push(values[best_id as usize]);
        } else {
            out.push(-1);
        }
    }
    out
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3636;
    let mut nums: Vec<i64> = Vec::new();
    for _i in 0..4000 {
        nums.push(1 + next_random(&mut state) % 32);
    }
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _q in 0..20000 {
        let l = next_random(&mut state) % 2000;
        let r = l + 1000
            + next_random(&mut state) % 1000;
        let t = 1 + next_random(&mut state) % 64;
        queries.push(vec![l, r, t]);
    }
    let ans = subarray_majority(&nums, &queries);
    let mut check: i64 = 0;
    for a in ans.iter() {
        check = (check * 131 + *a + 1) % 1000000007;
    }
    println!("20000 cases: checksum {}", check);
}
