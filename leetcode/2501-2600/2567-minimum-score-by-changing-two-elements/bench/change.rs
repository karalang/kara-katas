// LeetCode #2567 bench, Rust: the ★ arm (sort, then the least spread left
// after changing two ends) over 600 arrays of 3000 numbers, 10 passes.

fn minimize_sum(nums: &[i64]) -> i64 {
    let mut a = nums.to_vec();
    a.sort();
    let n = a.len();
    (a[n - 1] - a[2]).min(a[n - 3] - a[0]).min(a[n - 2] - a[1])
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
    let mut rng = Rng(2567);
    let mut arrays: Vec<Vec<i64>> = (0..600).map(|_| (0..3000).map(|_| rng.wide_random() % 1000000000 + 1).collect()).collect();
    let n = arrays.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        for a in arrays.iter_mut() {
            let at = (rng.next_random() % 3000) as usize;
            a[at] += pass;
        }
        let start = check % n;
        for i in 0..n {
            let v = minimize_sum(&arrays[((start + i) % n) as usize]);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    println!("10 passes over 600 arrays of 3000 numbers: checksum {check}");
}
