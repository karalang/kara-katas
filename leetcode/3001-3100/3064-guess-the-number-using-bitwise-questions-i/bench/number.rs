// LeetCode #3064 -- the bench, in Rust, the same as number.kara: one
// question per bit, 2^i for i from 0 to 29; the answer is 1 exactly when
// n has bit i.

// the judge's side: the hidden number, a count of the questions, and
// whether any asked outside [0, 2^30 - 1]
struct Problem {
    n: i32,
    calls: i64,
    out_of_range: bool,
}

impl Problem {
    fn common_set_bits(&mut self, num: i32) -> i32 {
        self.calls += 1;
        if num < 0 || num > (1 << 30) - 1 {
            self.out_of_range = true;
        }
        (self.n & num).count_ones() as i32
    }
}

fn find_number(problem: &mut Problem) -> i32 {
    let mut n = 0;
    for i in 0..30 {
        if problem.common_set_bits(1 << i) == 1 {
            n |= 1 << i;
        }
    }
    n
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 700000 hidden numbers from 1 to 2^30 - 1, all drawn before any is
    // found, each with a judge of its own
    let mut seed = 3064i64;
    let numbers: Vec<i32> = (0..700000)
        .map(|_| {
            let high = next_random(&mut seed);
            let low = next_random(&mut seed);
            (1 + (high * 32768 + low) % 1073741823) as i32
        })
        .collect();
    let mut total = 0i64;
    let mut check = 0i64;
    let mut asked = 0i64;
    for &n in numbers.iter() {
        let mut problem = Problem { n, calls: 0, out_of_range: false };
        let found = find_number(&mut problem) as i64;
        asked += problem.calls;
        total += found;
        check = (check * 31 + found) % 1000000007;
    }
    println!("700000 numbers, {} questions: sum {}, checksum {}", asked, total, check);
}
