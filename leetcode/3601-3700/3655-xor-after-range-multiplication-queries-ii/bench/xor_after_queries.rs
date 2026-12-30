// Bench for LeetCode #3655: the star arm
// on 8 cases generated in the loop. Each
// case has n = q = 12000, drawn from the
// LCG seeded 3655 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw
// = state / 65536 -- continuing across
// cases. First nums, 1 + draw % 1000000.
// Then each query: l uniform in
// 0..11999, r uniform in l..11999, k
// uniform in 1..64, v = 1 + draw %
// 100000, which the draw's range caps at
// 32768. Every stride is at or below the
// bound isqrt(12000) + 1 = 110, so this
// is the small-stride batching workload
// the II variant exists for: each query
// becomes two residue-chain events (one
// a modular inverse by Fermat), and the
// sweep touches every chain of every
// stride 1..64. Generation is inside the
// timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and
// prints "8 cases: checksum N".

const MOD: i64 = 1000000007;

fn mod_pow(base: i64, exp: i64) -> i64 {
    let mut result: i64 = 1;
    let mut b = base % MOD;
    let mut e = exp;
    while e > 0 {
        if e % 2 == 1 {
            result = (result * b) % MOD;
        }
        b = (b * b) % MOD;
        e /= 2;
    }
    result
}

fn xor_after_queries(nums: &[i64],
        queries: &[[i64; 4]]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let n = nums.len() as i64;
    let mut a: Vec<i64> = nums.to_vec();
    let bound = (n as f64).sqrt() as i64 + 1;
    let mut events: Vec<Vec<Vec<(i64, i64)>>> =
        (0..=bound)
            .map(|k| vec![Vec::new(); k as usize])
            .collect();
    for &[l, r, k, v] in queries {
        if k > bound {
            let mut idx = l;
            while idx <= r {
                a[idx as usize] =
                    (a[idx as usize] * v) % MOD;
                idx += k;
            }
        } else {
            let res = l % k;
            let t1 = (l - res) / k;
            let t2 = (r - res) / k;
            events[k as usize][res as usize]
                .push((t1, v));
            if t2 + 1 <= (n - 1 - res) / k {
                events[k as usize][res as usize]
                    .push((t2 + 1,
                        mod_pow(v, MOD - 2)));
            }
        }
    }
    for k in 1..=bound {
        for res in 0..k {
            let ev = &mut events[k as usize]
                [res as usize];
            if ev.is_empty() {
                continue;
            }
            ev.sort();
            let mut cur: i64 = 1;
            let mut ptr: usize = 0;
            let mut t: i64 = 0;
            let mut idx = res;
            while idx < n {
                while ptr < ev.len()
                        && ev[ptr].0 == t {
                    cur = (cur * ev[ptr].1) % MOD;
                    ptr += 1;
                }
                if cur != 1 {
                    a[idx as usize] =
                        (a[idx as usize] * cur) % MOD;
                }
                idx += k;
                t += 1;
            }
        }
    }
    a.iter().fold(0, |acc, x| acc ^ x)
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3655;
    let mut check: i64 = 0;
    for _case in 0..8 {
        let n: i64 = 12000;
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..n {
            nums.push(
                1 + next_random(&mut state) % 1000000);
        }
        let mut queries: Vec<[i64; 4]> = Vec::new();
        for _j in 0..12000 {
            let l = next_random(&mut state) % n;
            let r = l + next_random(&mut state)
                % (n - l);
            let k = 1 + next_random(&mut state) % 64;
            let v = 1
                + next_random(&mut state) % 100000;
            queries.push([l, r, k, v]);
        }
        let ans = xor_after_queries(&nums, &queries);
        check = (check * 131 + ans) % MOD;
    }
    println!("8 cases: checksum {}", check);
}
