// LeetCode #3467 bench -- Rust: the star arm (count
// the evens, fill with 0s, overwrite the tail with 1s)
// on 100 random arrays of n = 100000 from the LCG,
// values in 1..1000 -- scaled far beyond the n <= 100
// constraint so the work is measurable. The checksum
// folds in each output element.

fn transform_array(nums: &[i64]) -> Vec<i64> {
    let evens = nums.iter().filter(|x| *x % 2 == 0).count();
    let mut out = vec![0i64; nums.len()];
    for slot in out.iter_mut().skip(evens) {
        *slot = 1;
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3467;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums.push(1 + next_random(&mut seed) % 1000);
        }
        let result = transform_array(&nums);
        for v in result {
            check = (check * 131 + v) % 1000000007;
        }
    }
    println!("100 random cases: checksum {}", check);
}
