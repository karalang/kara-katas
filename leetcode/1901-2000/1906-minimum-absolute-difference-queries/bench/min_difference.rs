// LeetCode #1906: Minimum Absolute Difference Queries --
// the bench in Rust: the ★ arm over 20 calls, as min_difference.kara.

fn min_difference(nums: &Vec<i64>, queries: &Vec<Vec<i64>>) -> Vec<i64> {
    let n = nums.len();
    let mut before = vec![[0i64; 101]; n + 1];
    for i in 0..n {
        before[i + 1] = before[i];
        before[i + 1][nums[i] as usize] += 1;
    }
    let mut answers = Vec::new();
    for q in queries.iter() {
        let (l, r) = (q[0] as usize, q[1] as usize);
        let mut best: i64 = -1;
        let mut last: i64 = 0;
        for v in 1..101usize {
            if before[r + 1][v] > before[l][v] {
                let v = v as i64;
                if last > 0 && (best < 0 || v - last < best) {
                    best = v - last;
                }
                last = v;
            }
        }
        answers.push(best);
    }
    answers
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1906;
    let nums: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 100).collect();
    let mut sets: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..8 {
        let set: Vec<Vec<i64>> = (0..20000)
            .map(|_| {
                let l = next_random(&mut seed) % 99000;
                vec![l, l + next_random(&mut seed) % 1000]
            })
            .collect();
        sets.push(set);
    }
    let mut check: i64 = 0;
    for i in 0..20i64 {
        for a in min_difference(&nums, &sets[((check + i) % 8) as usize]).iter() {
            check = (check * 31 + a + 1) % 1000000007;
        }
    }
    println!("20 calls: checksum {}", check);
}
