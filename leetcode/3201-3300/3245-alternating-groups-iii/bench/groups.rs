// LeetCode #3245 -- the circle breaks wherever two neighbours share a
// colour, and between two breaks lies a run of alternating tiles; a
// run of length L holds L - s + 1 groups of size s when L >= s. The
// breaks are kept sorted, and two Fenwick trees over run lengths hold
// how many runs there are of each length and their total, so a count
// is two suffix sums. A recolouring flips at most two breaks, each
// splitting one run or joining two. With no break at all every tile
// starts a group.
// Here the breaks are a BTreeSet, as Kāra's SortedSet is a B-tree.

use std::collections::BTreeSet;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

struct Runs {
    n: i64,
    count: Vec<i64>,
    total: Vec<i64>,
}

impl Runs {
    fn add(&mut self, len: i64, sign: i64) {
        let mut i = len;
        while i <= self.n {
            self.count[i as usize] += sign;
            self.total[i as usize] += sign * len;
            i += i & -i;
        }
    }

    fn prefix(&self, len: i64) -> (i64, i64) {
        let mut i = len;
        let (mut c, mut t) = (0, 0);
        while i > 0 {
            c += self.count[i as usize];
            t += self.total[i as usize];
            i -= i & -i;
        }
        (c, t)
    }

    fn groups(&self, size: i64) -> i64 {
        let (all_c, all_t) = self.prefix(self.n);
        let (short_c, short_t) = self.prefix(size - 1);
        (all_t - short_t) - (size - 1) * (all_c - short_c)
    }
}

fn gap(n: i64, from: i64, to: i64) -> i64 {
    if from == to { n } else { (to - from + n) % n }
}

fn neighbours(breaks: &BTreeSet<i64>, p: i64) -> (i64, i64) {
    let before = match breaks.range(0..p).next_back() {
        Some(&b) => b,
        None => *breaks.iter().next_back().unwrap(),
    };
    let after = match breaks.range(p + 1..).next() {
        Some(&b) => b,
        None => *breaks.iter().next().unwrap(),
    };
    (before, after)
}

fn set_break(breaks: &mut BTreeSet<i64>, runs: &mut Runs, n: i64, p: i64, on: bool) {
    if on {
        if breaks.is_empty() {
            runs.add(n, 1);
        } else {
            let (before, after) = neighbours(breaks, p);
            runs.add(gap(n, before, after), -1);
            runs.add(gap(n, before, p), 1);
            runs.add(gap(n, p, after), 1);
        }
        breaks.insert(p);
    } else {
        breaks.remove(&p);
        if breaks.is_empty() {
            runs.add(n, -1);
        } else {
            let (before, after) = neighbours(breaks, p);
            runs.add(gap(n, before, p), -1);
            runs.add(gap(n, p, after), -1);
            runs.add(gap(n, before, after), 1);
        }
    }
}

fn number_of_alternating_groups(colors: &[i64], queries: &[Vec<i64>]) -> Vec<i64> {
    let n = colors.len() as i64;
    let mut colors = colors.to_vec();
    let mut breaks: BTreeSet<i64> = BTreeSet::new();
    let mut runs = Runs { n, count: vec![0; n as usize + 1], total: vec![0; n as usize + 1] };
    for i in 0..n {
        if colors[i as usize] == colors[((i + 1) % n) as usize] {
            set_break(&mut breaks, &mut runs, n, i, true);
        }
    }
    let mut answer: Vec<i64> = Vec::new();
    for q in queries {
        if q[0] == 1 {
            answer.push(if breaks.is_empty() { n } else { runs.groups(q[1]) });
        } else {
            let (i, c) = (q[1], q[2]);
            if colors[i as usize] != c {
                let left = (i + n - 1) % n;
                let was_left = colors[left as usize] == colors[i as usize];
                let was_right = colors[i as usize] == colors[((i + 1) % n) as usize];
                colors[i as usize] = c;
                set_break(&mut breaks, &mut runs, n, left, !was_left);
                set_break(&mut breaks, &mut runs, n, i, !was_right);
            }
        }
    }
    answer
}

fn bench_case(n: i64, count: i64, seed: &mut i64) -> (Vec<i64>, Vec<Vec<i64>>) {
    // an alternating circle with about one tile in 64 flipped, then
    // count queries, a count or a recolouring on a coin flip; a size
    // from 3 to 202, a tile and a colour at random
    let colors: Vec<i64> = (0..n).map(|i| (i + if next_random(seed) % 64 == 0 { 1 } else { 0 }) % 2).collect();
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        if next_random(seed) % 2 == 0 {
            queries.push(vec![1, 3 + next_random(seed) % 200]);
        } else {
            let i = next_random(seed) % n;
            queries.push(vec![2, i, next_random(seed) % 2]);
        }
    }
    (colors, queries)
}

fn main() {
    // 10 cases of 50000 tiles and 50000 queries, the constraints' most:
    // a nearly alternating circle, a count of groups of size 3 to 202 or
    // a recolouring on a coin flip; all drawn before any is answered
    let mut seed = 3245;
    let cases: Vec<(Vec<i64>, Vec<Vec<i64>>)> = (0..10).map(|_| bench_case(50000, 50000, &mut seed)).collect();
    let (mut counts, mut total, mut check) = (0i64, 0i64, 0i64);
    for (colors, queries) in &cases {
        for a in number_of_alternating_groups(colors, queries) {
            counts += 1;
            total += a;
            check = (check * 31 + a) % 1000000007;
        }
    }
    println!("10 cases of 50000 tiles and 50000 queries: {} counts, sum {}, checksum {}", counts, total, check);
}
