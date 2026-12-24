// LeetCode #3416 bench -- Rust: the star arm (fix the
// middle, sweep aggregate sums over compressed values) on 10
// random arrays from the LCG: 80000..100000 values over
// 0..7, so eight distinct values at the constraint scale and
// the O(n) sweep is the work. The checksum folds in each
// answer.

const MOD: i64 = 1000000007;

fn choose2(x: i64) -> i64 {
    x * (x - 1) / 2
}

fn mul_mod(a: i64, b: i64) -> i64 {
    (a % MOD) * (b % MOD) % MOD
}

fn sub_mod(a: i64, b: i64) -> i64 {
    (a - b + MOD) % MOD
}

fn subsequences_with_middle_mode(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    if n < 5 {
        return 0;
    }
    let mut vals: Vec<i64> = nums.to_vec();
    vals.sort();
    vals.dedup();
    let codes: Vec<i64> = nums
        .iter()
        .map(|x| vals.binary_search(x).unwrap() as i64)
        .collect();
    let d = vals.len() as i64;
    let mut left = vec![0i64; d as usize];
    let mut right = vec![0i64; d as usize];
    for i in 0..2 {
        left[codes[i] as usize] += 1;
    }
    for i in 3..n {
        right[codes[i as usize] as usize] += 1;
    }
    // Aggregate sums over all values: pp/ss/ps/pss/spp for
    // sum left^2, sum right^2, sum left*right,
    // sum left*right^2 and sum left^2*right.
    let (mut pp, mut ss, mut ps, mut pss, mut spp) = (0i64, 0i64, 0i64, 0i64, 0i64);
    for v in 0..d as usize {
        pp += left[v] * left[v];
        ss += right[v] * right[v];
        ps += left[v] * right[v];
        pss += left[v] * right[v] * right[v];
        spp += left[v] * left[v] * right[v];
    }
    let mut ans: i64 = 0;
    for i in 2..n - 2 {
        let a = codes[i as usize];
        let la = left[a as usize];
        let ra = right[a as usize];
        let lo = i - la;
        let ro = n - 1 - i - ra;
        let left_pairs = (lo * lo - (pp - la * la)) / 2;
        let right_pairs = (ro * ro - (ss - ra * ra)) / 2;
        let triple_left = lo * right_pairs - ro * (ps - la * ra) + (pss - la * ra * ra);
        let triple_right = ro * left_pairs - lo * (ps - la * ra) + (spp - la * la * ra);
        let mut cur = mul_mod(choose2(i), choose2(n - 1 - i));
        cur = sub_mod(cur, mul_mod(choose2(lo), choose2(ro)));
        cur = sub_mod(cur, mul_mod(mul_mod(la, lo), choose2(ro)));
        cur = sub_mod(cur, mul_mod(mul_mod(choose2(lo), ra), ro));
        cur = (cur + mul_mod(la, triple_left)) % MOD;
        cur = (cur + mul_mod(ra, triple_right)) % MOD;
        ans = (ans + cur) % MOD;
        // codes[i] joins the left side, then codes[i + 1]
        // leaves the right side; the aggregate updates run in
        // sequence, so they compose when the codes agree.
        let (l, r) = (left[a as usize], right[a as usize]);
        pp += 2 * l + 1;
        ps += r;
        pss += r * r;
        spp += (2 * l + 1) * r;
        left[a as usize] += 1;
        let b = codes[(i + 1) as usize];
        let (l, r) = (left[b as usize], right[b as usize]);
        ss += -2 * r + 1;
        ps -= l;
        pss += l * (-2 * r + 1);
        spp -= l * l;
        right[b as usize] -= 1;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3416;
    let mut check: i64 = 0;
    for _ in 0..10 {
        let n = (80000 + next_random(&mut seed) % 20001) as usize;
        let nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 8).collect();
        check = (check * 131 + subsequences_with_middle_mode(&nums)) % 1000000007;
    }
    println!("10 random cases: checksum {}", check);
}
