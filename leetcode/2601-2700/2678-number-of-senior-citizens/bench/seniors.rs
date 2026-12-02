// LeetCode #2678: Number of Senior Citizens -- benchmark. The ★ arm's
// count: the two age digits of each record read from its bytes, and the
// records over 60 counted. The same workload as seniors.kara.

fn count_seniors(details: &[String]) -> i64 {
    let mut count = 0;
    for d in details {
        let b = d.as_bytes();
        let age = (b[11] - b'0') as i64 * 10 + (b[12] - b'0') as i64;
        if age > 60 {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn record(seed: &mut i64, i: i64, age: i64) -> String {
    let phone = format!("{:05}{:05}", next_random(seed) % 100000, i % 100000);
    let gender = ["M", "F", "O"][(next_random(seed) % 3) as usize];
    format!("{}{}{:02}{:02}", phone, gender, age, i % 100)
}

fn main() {
    let n = 200000;
    let mut seed = 2678;
    let mut details: Vec<String> = Vec::new();
    for i in 0..n {
        let age = next_random(&mut seed) % 100;
        details.push(record(&mut seed, i, age));
    }
    let mut check = 0i64;
    for pass in 0..200 {
        for _ in 0..1000 {
            let k = place(&mut seed, n);
            let age = next_random(&mut seed) % 100;
            details[k as usize] = record(&mut seed, k, age);
        }
        check = (check * 1009 + count_seniors(&details) + pass) % 1000000007;
    }
    println!("200 passes over 200000 records: checksum {}", check);
}
