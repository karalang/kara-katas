// LeetCode #2563 bench, Rust: the ★ arm (sort, then two binary searches
// over the numbers after each one) over 300 arrays of 2000 numbers, 10
// passes.

fn count_fair_pairs(nums: &[i64], lower: i64, upper: i64) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut count = 0;
    for i in 0..sorted.len() {
        let rest = &sorted[i + 1..];
        let from = rest.partition_point(|&x| x < lower - sorted[i]);
        let to = rest.partition_point(|&x| x <= upper - sorted[i]);
        count += (to - from) as i64;
    }
    count
}

struct Rng(i64);

impl Rng {
    fn next_random(&mut self) -> i64 {
        self.0 = (self.0 * 1103515245 + 12345) % 2147483648;
        self.0 / 65536
    }

    fn wide_random(&mut self) -> i64 {
        let hi = self.next_random();
        hi * 32768 + self.next_random()
    }
}

fn main() {
    let mut rng = Rng(2563);
    let mut arrays: Vec<Vec<i64>> = (0..300).map(|_| (0..2000).map(|_| rng.wide_random() % 2000000001 - 1000000000).collect()).collect();
    let n = arrays.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        for a in arrays.iter_mut() {
            let at = (rng.next_random() % 2000) as usize;
            a[at] += pass;
        }
        let start = check % n;
        for i in 0..n {
            let a = rng.wide_random() % 2000000001 - 1000000000;
            let b = rng.wide_random() % 2000000001 - 1000000000;
            let v = count_fair_pairs(&arrays[((start + i) % n) as usize], a.min(b), a.max(b));
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    println!("10 passes over 300 arrays of 2000 numbers: checksum {check}");
}
