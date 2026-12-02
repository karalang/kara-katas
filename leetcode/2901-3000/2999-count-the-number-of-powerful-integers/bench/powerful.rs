// LeetCode #2999: Count the Number of Powerful Integers -- the bench
// twin of powerful.kara: the count up to n, walking n's prefix digit by
// digit, taken at finish and at start - 1.

fn up_to(n: i64, limit: i64, s: &str) -> i64 {
    let t = n.to_string();
    if t.len() < s.len() {
        return 0;
    }
    let free = t.len() - s.len();
    let b = t.as_bytes();
    let mut count = 0i64;
    for i in 0..free {
        let d = (b[i] - b'0') as i64;
        let rest = (free - i - 1) as u32;
        if d > limit {
            return count + (limit + 1).pow(rest + 1);
        }
        count += d * (limit + 1).pow(rest);
    }
    if &b[free..] >= s.as_bytes() {
        count += 1;
    }
    count
}

fn number_of_powerful_int(start: i64, finish: i64, limit: i64, s: &str) -> i64 {
    up_to(finish, limit, s) - up_to(start - 1, limit, s)
}

static mut SEED: i64 = 2999;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn some_number(most: i64) -> i64 {
    let len = 1 + next_random() % most;
    let mut x = 1 + next_random() % 9;
    for _ in 1..len {
        x = x * 10 + next_random() % 10;
    }
    x
}

fn main() {
    let (count, rounds) = (500000, 10i64);
    let mut cases: Vec<(i64, i64, i64, String)> = Vec::new();
    for _ in 0..count {
        let finish = some_number(15);
        let start = 1 + some_number(15) % finish;
        let limit = 1 + next_random() % 9;
        let len = 1 + next_random() % finish.to_string().len() as i64;
        let mut s = (1 + next_random() % limit).to_string();
        for _ in 1..len {
            s += &(next_random() % (limit + 1)).to_string();
        }
        cases.push((start, finish, limit, s));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (start, finish, limit, s) in &cases {
            check = (check * 31 + number_of_powerful_int(*start, *finish, *limit, s) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} cases, {} rounds: checksum {}", count, rounds, check);
}
