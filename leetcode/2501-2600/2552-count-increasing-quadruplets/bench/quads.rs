// LeetCode #2552 bench, Rust: the ★ arm (a count of triples ending at
// each j, closed by each new index above it in value) over 3
// permutations of 4000 values, 3 passes.

fn count_quadruplets(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut ways = vec![0i64; n];
    let mut total = 0;
    for k in 0..n {
        let mut smaller = 0;
        for j in 0..k {
            if nums[j] < nums[k] {
                smaller += 1;
                total += ways[j];
            } else {
                ways[j] += smaller;
            }
        }
    }
    total
}

fn main() {
    let mut seed: i64 = 2552;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut perms: Vec<Vec<i64>> = Vec::new();
    for _ in 0..3 {
        let mut p: Vec<i64> = (1..=4000).collect();
        for i in (1..p.len()).rev() {
            let j = (next_random() % (i as i64 + 1)) as usize;
            p.swap(i, j);
        }
        perms.push(p);
    }
    let n = perms.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..3 {
        let start = check % n;
        for i in 0..n {
            let a = count_quadruplets(&perms[((start + i) % n) as usize]);
            check = (check * 31 + a % 1000000007 + pass) % 1000000007;
        }
    }
    println!("3 passes over 3 permutations of 4000 values: checksum {check}");
}
