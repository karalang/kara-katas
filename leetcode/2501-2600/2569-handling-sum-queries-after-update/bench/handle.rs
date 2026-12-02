// LeetCode #2569: Handling Sum Queries After Update -- the ★ arm's lazy
// flip segment tree, benched; mirrors handle.kara.

struct FlipTree {
    ones: Vec<i64>,
    flip: Vec<bool>,
}

impl FlipTree {
    fn build(&mut self, bits: &[i64], node: usize, lo: usize, hi: usize) {
        if lo == hi {
            self.ones[node] = bits[lo];
            return;
        }
        let mid = (lo + hi) / 2;
        self.build(bits, 2 * node, lo, mid);
        self.build(bits, 2 * node + 1, mid + 1, hi);
        self.ones[node] = self.ones[2 * node] + self.ones[2 * node + 1];
    }

    fn apply(&mut self, node: usize, lo: usize, hi: usize) {
        self.ones[node] = (hi - lo + 1) as i64 - self.ones[node];
        self.flip[node] = !self.flip[node];
    }

    fn toggle(&mut self, node: usize, lo: usize, hi: usize, l: usize, r: usize) {
        if r < lo || hi < l {
            return;
        }
        if l <= lo && hi <= r {
            self.apply(node, lo, hi);
            return;
        }
        let mid = (lo + hi) / 2;
        if self.flip[node] {
            self.apply(2 * node, lo, mid);
            self.apply(2 * node + 1, mid + 1, hi);
            self.flip[node] = false;
        }
        self.toggle(2 * node, lo, mid, l, r);
        self.toggle(2 * node + 1, mid + 1, hi, l, r);
        self.ones[node] = self.ones[2 * node] + self.ones[2 * node + 1];
    }
}

fn handle_query(nums1: &[i64], nums2: &[i64], queries: &[Vec<i64>]) -> Vec<i64> {
    let n = nums1.len();
    let mut tree = FlipTree { ones: vec![0; 4 * n], flip: vec![false; 4 * n] };
    tree.build(nums1, 1, 0, n - 1);
    let mut sum: i64 = nums2.iter().sum();
    let mut answer = Vec::new();
    for q in queries {
        match q[0] {
            1 => tree.toggle(1, 0, n - 1, q[1] as usize, q[2] as usize),
            2 => sum += q[1] * tree.ones[1],
            _ => answer.push(sum),
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2569;
    let mut ones: Vec<Vec<i64>> = Vec::new();
    let mut nums: Vec<Vec<i64>> = Vec::new();
    for _ in 0..200 {
        let bits: Vec<i64> = (0..3000).map(|_| next_random(&mut seed) % 2).collect();
        let values: Vec<i64> = (0..3000).map(|_| next_random(&mut seed) * 31 % 1000000).collect();
        ones.push(bits);
        nums.push(values);
    }
    let count = ones.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10i64 {
        for a in 0..count as usize {
            let at = (next_random(&mut seed) % 3000) as usize;
            nums[a][at] += pass;
        }
        let start = check % count;
        for i in 0..count {
            let mut queries: Vec<Vec<i64>> = Vec::new();
            for _ in 0..600 {
                let kind = next_random(&mut seed) % 3 + 1;
                if kind == 1 {
                    let a = next_random(&mut seed) % 3000;
                    let b = next_random(&mut seed) % 3000;
                    queries.push(vec![1, a.min(b), a.max(b)]);
                } else if kind == 2 {
                    queries.push(vec![2, next_random(&mut seed) * 31 % 1000000 + 1, 0]);
                } else {
                    queries.push(vec![3, 0, 0]);
                }
            }
            let at = ((start + i) % count) as usize;
            for v in handle_query(&ones[at], &nums[at], &queries) {
                check = (check * 31 + v % 1000000007 + pass) % 1000000007;
            }
        }
    }
    println!("10 passes over 200 arrays of 3000 bits: checksum {}", check);
}
