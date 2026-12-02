// LeetCode #2568 bench, Rust: the ★ arm (the least power of two missing
// from a set of the numbers) over 100 arrays of 10000 numbers, 10 passes.
use std::collections::HashSet;

fn min_impossible_or(nums: &[i64]) -> i64 {
    let present: HashSet<i64> = nums.iter().copied().collect();
    let mut p = 1;
    while present.contains(&p) {
        p *= 2;
    }
    p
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

    fn draw(&mut self) -> i64 {
        if self.next_random() % 2 == 0 {
            1 << (self.next_random() % 20)
        } else {
            self.wide_random() % 1000000000 + 1
        }
    }
}

fn main() {
    let mut rng = Rng(2568);
    let mut arrays: Vec<Vec<i64>> = (0..100).map(|_| (0..10000).map(|_| rng.draw()).collect()).collect();
    let n = arrays.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        for a in arrays.iter_mut() {
            let at = (rng.next_random() % 10000) as usize;
            a[at] = 1 << (rng.next_random() % 20);
        }
        let start = check % n;
        for i in 0..n {
            let v = min_impossible_or(&arrays[((start + i) % n) as usize]);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    println!("10 passes over 100 arrays of 10000 numbers: checksum {check}");
}
