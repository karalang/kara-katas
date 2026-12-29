// Bench for LeetCode #3624: the star
// arm on 3 cases, each with n = 100000
// elements and q = 100000 queries (both
// constraint ceilings) generated in the
// loop from the LCG seeded 3624 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. Each element
// is pool[draw % 12] for the
// twelve-value pool of depths 0..4 used
// in the harness. Each query draws kind
// = draw % 3: kind 2 is an update [2,
// draw % n, pool[draw % 12]]; otherwise
// a range count [1, l, r, draw % 6]
// with l and r two draws modulo n,
// swapped into order. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got)
// % 1000000007 and prints "3 cases:
// checksum 242435102".

fn depth_of(x: i64) -> i64 {
    if x <= 0 {
        return -1;
    }
    let mut v = x;
    let mut d: i64 = 0;
    while v != 1 {
        v = v.count_ones() as i64;
        d += 1;
    }
    d
}

fn bit_add(bit: &mut [i64], n: i64, k: i64,
        idx: i64, delta: i64) {
    let stride = n + 2;
    let mut i = idx + 1;
    while i <= n {
        bit[(k * stride + i) as usize]
            += delta;
        i += i & -i;
    }
}

fn bit_prefix(bit: &[i64], n: i64, k: i64,
        idx: i64) -> i64 {
    if idx < 0 {
        return 0;
    }
    let stride = n + 2;
    let mut total: i64 = 0;
    let mut i = idx + 1;
    while i > 0 {
        total += bit[(k * stride + i) as usize];
        i -= i & -i;
    }
    total
}

fn popcount_depth_ii(nums: &[i64],
        queries: &[Vec<i64>]) -> Vec<i64> {
    let n = nums.len() as i64;
    let stride = n + 2;
    let mut depths: Vec<i64> = nums.iter()
        .map(|x| depth_of(*x)).collect();
    let mut bit: Vec<i64> =
        vec![0; (6 * stride) as usize];
    for i in 0..n {
        let d = depths[i as usize];
        if (0..=5).contains(&d) {
            bit[(d * stride + i + 1) as usize]
                += 1;
        }
    }
    for i in 1..=n {
        let j = i + (i & -i);
        if j <= n {
            for k in 0..6 {
                bit[(k * stride + j) as usize]
                    += bit[(k * stride + i)
                        as usize];
            }
        }
    }
    let mut answers: Vec<i64> = Vec::new();
    for q in queries {
        if !q.is_empty() && q[0] == 1 {
            if q.len() != 4 {
                continue;
            }
            let (l, r, k) = (q[1], q[2], q[3]);
            if k < 0 || k > 5 || l < 0
                    || r >= n || l > r {
                answers.push(0);
            } else {
                answers.push(
                    bit_prefix(&bit, n, k, r)
                    - bit_prefix(
                        &bit, n, k, l - 1));
            }
        } else if !q.is_empty() && q[0] == 2 {
            if q.len() != 3 {
                continue;
            }
            let idx = q[1];
            if idx < 0 || idx >= n {
                continue;
            }
            let old = depths[idx as usize];
            let new = depth_of(q[2]);
            if old != new {
                if (0..=5).contains(&old) {
                    bit_add(&mut bit, n,
                        old, idx, -1);
                }
                if (0..=5).contains(&new) {
                    bit_add(&mut bit, n,
                        new, idx, 1);
                }
                depths[idx as usize] = new;
            }
        }
    }
    answers
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let vals: [i64; 12] = [1, 2, 3, 4, 7, 15,
        31, 127, 255, 1024, 1000000000000000,
        562949953421312];
    let mut state: i64 = 3624;
    let mut check: i64 = 0;
    for _case in 0..3 {
        let mut nums: Vec<i64> =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            nums.push(vals[
                (next_random(&mut state) % 12)
                    as usize]);
        }
        let mut queries: Vec<Vec<i64>> =
            Vec::with_capacity(100000);
        for _j in 0..100000 {
            if next_random(&mut state) % 3
                    == 2 {
                let idx =
                    next_random(&mut state)
                        % 100000;
                let val = vals[
                    (next_random(&mut state)
                        % 12) as usize];
                queries.push(vec![2, idx, val]);
            } else {
                let mut l =
                    next_random(&mut state)
                        % 100000;
                let mut r =
                    next_random(&mut state)
                        % 100000;
                if l > r {
                    std::mem::swap(&mut l, &mut r);
                }
                let k =
                    next_random(&mut state) % 6;
                queries.push(vec![1, l, r, k]);
            }
        }
        for a in popcount_depth_ii(
                &nums, &queries) {
            check = (check * 131 + a)
                % 1000000007;
        }
    }
    println!("3 cases: checksum {}", check);
}
