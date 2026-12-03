// LeetCode #3224 -- a difference array over the target gap X. A pair
// (a, b) with a <= b costs nothing when X = b - a; one change reaches
// any X up to max(b, k - a); past that it needs two. Each pair adds its
// cost over the X axis as four steps, and a running sum over 0..=k
// finds the cheapest X. O(n + k)

fn min_changes(nums: &Vec<i64>, k: i64) -> i64 {
    let n = nums.len();
    let mut steps: Vec<i64> = vec![0; (k + 2) as usize];
    for i in 0..n / 2 {
        let low = nums[i].min(nums[n - 1 - i]);
        let high = nums[i].max(nums[n - 1 - i]);
        let gap = (high - low) as usize;
        let reach = high.max(k - low) as usize;
        steps[0] += 1;
        steps[gap] -= 1;
        steps[gap + 1] += 1;
        steps[reach + 1] += 1;
    }
    let mut best = n as i64;
    let mut cost = 0;
    for x in 0..=k as usize {
        cost += steps[x];
        best = best.min(cost);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    (a * 32768 + next_random(seed)) % (top + 1)
}

fn main() {
    let mut seed = 3224;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut nums: Vec<i64> = (0..100000).map(|_| draw(100000, &mut seed)).collect();
        for i in 0..25000 {
            nums[99999 - 2 * i] = (nums[2 * i] + next_random(&mut seed) % 50).min(100000);
        }
        arrays.push(nums);
    }
    let mut total = 0;
    let mut check: i64 = 0;
    for _ in 0..15 {
        for nums in arrays.iter() {
            let changes = min_changes(nums, 100000);
            total += changes;
            check = (check * 31 + changes) % 1000000007;
        }
    }
    println!("10 arrays of 100000 values, 15 rounds: change sum {total}, checksum {check}");
}
