// LeetCode #3395 bench -- Rust: the star arm (fix the
// middle, sweep pair counts over compressed values) on 40
// random arrays from the LCG: 8000..12000 values over 0..7,
// so eight distinct values and the per-middle frequency scan
// is the work. The checksum folds in each answer.

const MOD: i64 = 1000000007;

fn choose2(x: i64) -> i64 {
    x * (x - 1) / 2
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
    let mut ans: i64 = 0;
    for i in 2..n - 2 {
        let a = codes[i as usize];
        let la = left[a as usize];
        let ra = right[a as usize];
        let lo = i - la;
        let ro = n - 1 - i - ra;
        let mut left_sq: i64 = 0;
        let mut right_sq: i64 = 0;
        for v in 0..d {
            if v != a {
                left_sq += left[v as usize] * left[v as usize];
                right_sq += right[v as usize] * right[v as usize];
            }
        }
        let left_pairs = (lo * lo - left_sq) / 2;
        let right_pairs = (ro * ro - right_sq) / 2;
        let mut triple_left: i64 = 0;
        let mut triple_right: i64 = 0;
        for v in 0..d {
            if v != a {
                triple_left +=
                    left[v as usize] * (right_pairs - right[v as usize] * (ro - right[v as usize]));
                triple_right +=
                    right[v as usize] * (left_pairs - left[v as usize] * (lo - left[v as usize]));
            }
        }
        let cur = choose2(i) * choose2(n - 1 - i)
            - choose2(lo) * choose2(ro)
            - la * lo * choose2(ro)
            - choose2(lo) * ra * ro
            + la * triple_left
            + ra * triple_right;
        ans = (ans + cur) % MOD;
        left[a as usize] += 1;
        right[codes[(i + 1) as usize] as usize] -= 1;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3395;
    let mut check: i64 = 0;
    for _ in 0..40 {
        let n = (8000 + next_random(&mut seed) % 4001) as usize;
        let nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 8).collect();
        check = (check * 131 + subsequences_with_middle_mode(&nums)) % 1000000007;
    }
    println!("40 random cases: checksum {}", check);
}
