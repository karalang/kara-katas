// LeetCode #3229 -- work on the differences d = target - nums. One
// operation moves a stretch of d by 1 toward 0, so where d keeps its
// sign a place can ride the operations of its left neighbour and pays
// only what it rises above it; where the sign turns, or at the start,
// it pays its whole size. One pass. O(n)

fn minimum_operations(nums: &Vec<i64>, target: &Vec<i64>) -> i64 {
    let mut total = 0;
    let mut previous: i64 = 0;
    for i in 0..nums.len() {
        let d = target[i] - nums[i];
        if (d > 0 && previous > 0) || (d < 0 && previous < 0) {
            total += (d.abs() - previous.abs()).max(0);
        } else {
            total += d.abs();
        }
        previous = d;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3229;
    let mut pairs: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..10 {
        let nums: Vec<i64> = (0..100000).map(|_| 50000000 + next_random(&mut seed) % 1000).collect();
        let mut target: Vec<i64> = Vec::new();
        let mut lean = 0;
        for i in 0..100000 {
            if next_random(&mut seed) % 50 == 0 {
                lean = next_random(&mut seed) % 2000 - 1000;
            }
            target.push(nums[i] + lean + next_random(&mut seed) % 200 - 100);
        }
        pairs.push((nums, target));
    }
    let mut total = 0;
    let mut check: i64 = 0;
    for _ in 0..25 {
        for (nums, target) in pairs.iter() {
            let ops = minimum_operations(nums, target);
            total += ops;
            check = (check * 31 + ops) % 1000000007;
        }
    }
    println!("10 pairs of 100000 values, 25 rounds: operation sum {total}, checksum {check}");
}
