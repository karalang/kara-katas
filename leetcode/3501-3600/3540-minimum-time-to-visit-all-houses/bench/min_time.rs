// LeetCode #3540 bench -- Rust: the star
// arm (prefix sums in both directions,
// O(1) per leg) on 6000 cases generated in
// the loop from the LCG (seed 3540). Each
// case has n = 1000 houses and 1000
// queries: the 1000 forward edges, then
// the 1000 backward edges, are each 1 + 3 *
// draw (draw = seed / 65536 after advancing
// seed = (seed * 1103515245 + 12345) %
// 2147483648, so edges lie in 1..=98302),
// and each query is draw % 1000, bumped by
// one modulo 1000 when it would repeat the
// previous house (house 0 before the first
// query). Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 + got) %
// 1000000007.

fn min_time(forward: &Vec<i64>,
            backward: &Vec<i64>,
            queries: &Vec<i64>) -> i64 {
    let n = forward.len();
    let mut pref_f = vec![0i64; n + 1];
    let mut pref_b = vec![0i64; n + 1];
    for i in 0..n {
        pref_f[i + 1] = pref_f[i] + forward[i];
        pref_b[i + 1] = pref_b[i] + backward[i];
    }
    let total_f = pref_f[n];
    let total_b = pref_b[n];
    let mut cur: i64 = 0;
    let mut total: i64 = 0;
    for &t in queries {
        let cost_f = if t >= cur {
            pref_f[t as usize] - pref_f[cur as usize]
        } else {
            pref_f[t as usize] + total_f
                - pref_f[cur as usize]
        };
        let cost_b = if cur >= t {
            pref_b[(cur + 1) as usize]
                - pref_b[(t + 1) as usize]
        } else {
            pref_b[(cur + 1) as usize] + total_b
                - pref_b[(t + 1) as usize]
        };
        total += cost_f.min(cost_b);
        cur = t;
    }
    total
}

fn main() {
    let mut seed: i64 = 3540;
    let mut check: i64 = 0;
    for _case in 0..6000 {
        let mut forward: Vec<i64> = Vec::new();
        let mut backward: Vec<i64> = Vec::new();
        let mut queries: Vec<i64> = Vec::new();
        for _i in 0..1000 {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            forward.push(1 + (seed / 65536) * 3);
        }
        for _i in 0..1000 {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            backward.push(1 + (seed / 65536) * 3);
        }
        let mut prev: i64 = 0;
        for _i in 0..1000 {
            seed = (seed * 1103515245 + 12345)
                % 2147483648;
            let mut q = (seed / 65536) % 1000;
            if q == prev {
                q = (q + 1) % 1000;
            }
            queries.push(q);
            prev = q;
        }
        check = (check * 131
            + min_time(&forward, &backward,
                &queries)) % 1000000007;
    }
    println!("6000 cases: checksum {}", check);
}
