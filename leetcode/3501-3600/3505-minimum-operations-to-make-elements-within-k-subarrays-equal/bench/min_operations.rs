// LeetCode #3505 bench -- Rust: the star arm
// (sliding BTreeMap lo/hi window costs plus the
// two-row DP) on 10 arrays from the LCG (seed
// 3505), each 10000 values in -1000000..1000000
// (two draws combined per value, since one draw
// only reaches 32767), x = 250, k = 15. The
// checksum folds in each answer. Generation is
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
        match self.lo.iter().next_back() {
            Some((v, _c)) => *v,
            None => 0,
        }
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
            let v = match self.hi.iter().next() {
                Some((v, _c)) => *v,
                None => 0,
            };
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

fn min_operations(nums: &[i64], x: usize, k: usize) -> i64 {
    let n = nums.len();
    let mut w = Window::new();
    let mut costs: Vec<i64> = Vec::new();
    for i in 0..n {
        if i >= x {
            w.remove(nums[i - x]);
        }
        w.add(nums[i]);
        if i + 1 >= x {
            costs.push(w.cost());
        }
    }
    let inf = i64::MAX / 4;
    let mut prev = vec![0i64; n + 1];
    for _t in 0..k {
        let mut cur = vec![inf; n + 1];
        for i in 1..=n {
            cur[i] = cur[i - 1];
            if i >= x && prev[i - x] != inf {
                let cand = prev[i - x] + costs[i - x];
                if cand < cur[i] {
                    cur[i] = cand;
                }
            }
        }
        prev = cur;
    }
    prev[n]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3505;
    let mut check: i64 = 0;
    for _case in 0..10 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..10000 {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            nums.push((hi * 32768 + lo) % 2000001 - 1000000);
        }
        let got = min_operations(&nums, 250, 15);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("10 random cases: checksum {}", check);
}
