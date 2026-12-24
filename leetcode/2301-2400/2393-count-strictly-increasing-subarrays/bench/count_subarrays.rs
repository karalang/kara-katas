// LeetCode #2393 bench -- Rust: the star arm (ending-run scan)
// on 2000 random cases from the LCG: 1..1000 elements each,
// values 1..32768 (the LCG output range, capped at 10^6).

fn count_subarrays(nums: &[i64]) -> i64 {
    let mut total = 0;
    let mut run = 0;
    let mut prev: Option<i64> = None;
    for &x in nums {
        run = match prev {
            Some(p) if x > p => run + 1,
            _ => 1,
        };
        total += run;
        prev = Some(x);
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2393;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 1 + next_random(&mut seed) % 1000;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed) % 1000000);
        }
        let got = count_subarrays(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
