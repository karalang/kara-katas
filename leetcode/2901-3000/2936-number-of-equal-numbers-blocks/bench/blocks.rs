// LeetCode #2936 bench -- mirror of blocks.kara: from each block's first
// cell, a binary search for its last cell.
struct BigArray {
    ends: Vec<i64>,
    values: Vec<i64>,
}

impl BigArray {
    fn from_blocks(lengths: &[i64], values: &[i64]) -> BigArray {
        let mut ends = Vec::new();
        let mut total = 0;
        for len in lengths {
            total += len;
            ends.push(total);
        }
        BigArray { ends, values: values.to_vec() }
    }

    fn at(&self, index: i64) -> i64 {
        let mut lo = 0;
        let mut hi = self.ends.len() - 1;
        while lo < hi {
            let mid = (lo + hi) / 2;
            if self.ends[mid] > index {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        self.values[lo]
    }

    fn size(&self) -> i64 {
        self.ends[self.ends.len() - 1]
    }
}

fn count_blocks(nums: &BigArray) -> i64 {
    let n = nums.size();
    let mut blocks = 0;
    let mut start = 0;
    while start < n {
        let value = nums.at(start);
        let mut lo = start;
        let mut hi = n - 1;
        while lo < hi {
            let mid = lo + (hi - lo + 1) / 2;
            if nums.at(mid) == value {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        blocks += 1;
        start = lo + 1;
    }
    blocks
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 60;
    let rounds = 2;
    let mut seed = 2936;
    let mut cases: Vec<BigArray> = Vec::new();
    for _ in 0..count {
        let lengths: Vec<i64> = (0..1000)
            .map(|_| {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                1 + (a * 32768 + b) % 1000000000000
            })
            .collect();
        let values: Vec<i64> = (0..1000).map(|b| 1 + b * 40000 + next_random(&mut seed)).collect();
        cases.push(BigArray::from_blocks(&lengths, &values));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + count_blocks(nums) + round) % 1000000007;
        }
    }
    println!("{} arrays of 1000 blocks, {} rounds: checksum {}", count, rounds, check);
}
