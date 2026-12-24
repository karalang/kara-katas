// LeetCode #3422 bench -- Rust: the star arm (a
// sliding window split into two BTreeMap multisets
// with sums) on 5 arrays from the LCG, each 100000
// values in -1000000..1000000 (two draws combined,
// since one draw only reaches 32767), k = 50000.
// The checksum folds in each answer. Generation is
// inside the timed region.
use std::collections::BTreeMap;

fn bump_count(map: &mut BTreeMap<i64, i64>, x: i64, delta: i64) {
    let c = map.get(&x).copied().unwrap_or(0) + delta;
    if c == 0 {
        map.remove(&x);
    } else {
        map.insert(x, c);
    }
}

struct Window {
    lo: BTreeMap<i64, i64>,
    hi: BTreeMap<i64, i64>,
    lo_n: i64,
    hi_n: i64,
    lo_sum: i64,
    hi_sum: i64,
}

impl Window {
    fn new() -> Self {
        Window {
            lo: BTreeMap::new(),
            hi: BTreeMap::new(),
            lo_n: 0,
            hi_n: 0,
            lo_sum: 0,
            hi_sum: 0,
        }
    }

    fn median(&self) -> i64 {
        self.lo.last_key_value().map(|(&v, _)| v).unwrap_or(0)
    }

    fn rebalance(&mut self) {
        let target = (self.lo_n + self.hi_n + 1) / 2;
        while self.lo_n > target {
            let v = self.median();
            bump_count(&mut self.lo, v, -1);
            bump_count(&mut self.hi, v, 1);
            self.lo_n -= 1;
            self.hi_n += 1;
            self.lo_sum -= v;
            self.hi_sum += v;
        }
        while self.lo_n < target && self.hi_n > 0 {
            let v = self.hi.first_key_value().map(|(&v, _)| v).unwrap_or(0);
            bump_count(&mut self.hi, v, -1);
            bump_count(&mut self.lo, v, 1);
            self.hi_n -= 1;
            self.lo_n += 1;
            self.hi_sum -= v;
            self.lo_sum += v;
        }
    }

    fn add(&mut self, x: i64) {
        if self.lo_n == 0 || x <= self.median() {
            bump_count(&mut self.lo, x, 1);
            self.lo_n += 1;
            self.lo_sum += x;
        } else {
            bump_count(&mut self.hi, x, 1);
            self.hi_n += 1;
            self.hi_sum += x;
        }
        self.rebalance();
    }

    fn remove(&mut self, x: i64) {
        if x <= self.median() {
            bump_count(&mut self.lo, x, -1);
            self.lo_n -= 1;
            self.lo_sum -= x;
        } else {
            bump_count(&mut self.hi, x, -1);
            self.hi_n -= 1;
            self.hi_sum -= x;
        }
        self.rebalance();
    }

    fn cost(&self) -> i64 {
        let med = self.median();
        med * self.lo_n - self.lo_sum + self.hi_sum - med * self.hi_n
    }
}

fn minimum_operations_to_make_subarray_elements_equal(nums: &[i64], k: i64) -> i64 {
    if k <= 0 || k as usize > nums.len() {
        return 0;
    }
    let mut w = Window::new();
    let mut ans = -1i64;
    for i in 0..nums.len() {
        if i as i64 >= k {
            w.remove(nums[i - k as usize]);
        }
        w.add(nums[i]);
        if i as i64 + 1 >= k {
            let c = w.cost();
            if ans < 0 || c < ans {
                ans = c;
            }
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3422;
    let mut check: i64 = 0;
    for _q in 0..5 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            nums.push((a * 32768 + b) % 2000001 - 1000000);
        }
        let got = minimum_operations_to_make_subarray_elements_equal(&nums, 50000);
        check = (check * 131 + got) % 1000000007;
    }
    println!("5 queries: checksum {}", check);
}
