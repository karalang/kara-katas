// Mirror of peaks.kara (the ★ arm) and its bench.

struct Fenwick {
    tree: Vec<i64>,
}

impl Fenwick {
    fn new(n: usize) -> Fenwick {
        Fenwick { tree: vec![0; n + 1] }
    }

    fn add(&mut self, i: usize, delta: i64) {
        let mut k = i + 1;
        while k < self.tree.len() {
            self.tree[k] += delta;
            k += k & k.wrapping_neg();
        }
    }

    // the sum of the flags at 0 .. i - 1
    fn prefix(&self, i: usize) -> i64 {
        let mut k = i;
        let mut sum = 0;
        while k > 0 {
            sum += self.tree[k];
            k -= k & k.wrapping_neg();
        }
        sum
    }
}

fn is_peak(nums: &[i64], i: usize) -> i64 {
    if i > 0 && i + 1 < nums.len() && nums[i] > nums[i - 1] && nums[i] > nums[i + 1] { 1 } else { 0 }
}

fn count_of_peaks(mut nums: Vec<i64>, queries: &[[i64; 3]]) -> Vec<i64> {
    let n = nums.len();
    let mut flags = Fenwick::new(n);
    for i in 0..n {
        flags.add(i, is_peak(&nums, i));
    }
    let mut answers = Vec::new();
    for query in queries {
        if query[0] == 1 {
            let (l, r) = (query[1] as usize, query[2] as usize);
            answers.push(if r - l < 2 { 0 } else { flags.prefix(r) - flags.prefix(l + 1) });
        } else {
            let i = query[1] as usize;
            let (lo, hi) = (i.saturating_sub(1), (i + 1).min(n - 1));
            for j in lo..=hi {
                flags.add(j, -is_peak(&nums, j));
            }
            nums[i] = query[2];
            for j in lo..=hi {
                flags.add(j, is_peak(&nums, j));
            }
        }
    }
    answers
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3187;
    let mut cases: Vec<(Vec<i64>, Vec<[i64; 3]>)> = Vec::new();
    for _ in 0..4 {
        let nums: Vec<i64> = (0..100000)
            .map(|_| {
                let r = next_random(&mut seed) * 32768;
                1 + (r + next_random(&mut seed)) % 100000
            })
            .collect();
        let queries: Vec<[i64; 3]> = (0..100000)
            .map(|_| {
                if next_random(&mut seed) % 3 == 0 {
                    let i = next_random(&mut seed) % 100000;
                    [2, i, 1 + next_random(&mut seed) % 100000]
                } else {
                    let a = next_random(&mut seed) % 100000;
                    let b = next_random(&mut seed) % 100000;
                    [1, a.min(b), a.max(b)]
                }
            })
            .collect();
        cases.push((nums, queries));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..3 {
        for (nums, queries) in cases.iter() {
            for a in count_of_peaks(nums.clone(), queries) {
                total += a;
                check = (check * 31 + a + 1) % 1000000007;
            }
        }
    }
    println!("4 arrays of 100000 values and 100000 queries, 3 rounds: count sum {}, checksum {}", total, check);
}
