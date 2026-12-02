// LeetCode #2566 bench, Rust: the ★ arm (the first digit that is not 9
// raised to 9, the first digit lowered to 0, both read off the decimal
// text) over 300000 numbers, 10 passes.

fn remapped(text: &str, from: char, to: char) -> i64 {
    let mut value = 0;
    for c in text.chars() {
        let d = if c == from { to } else { c };
        value = value * 10 + d.to_digit(10).unwrap() as i64;
    }
    value
}

fn min_max_difference(num: i64) -> i64 {
    let text = num.to_string();
    let first = text.chars().next().unwrap();
    let high = match text.chars().find(|&c| c != '9') {
        Some(c) => remapped(&text, c, '9'),
        None => num,
    };
    high - remapped(&text, first, '0')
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
}

fn main() {
    let mut rng = Rng(2566);
    let mut nums: Vec<i64> = (0..300000).map(|_| rng.wide_random() % 100000000 + 1).collect();
    let n = nums.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        for _ in 0..3000 {
            let at = (rng.wide_random() % n) as usize;
            nums[at] = rng.wide_random() % 100000000 + 1;
        }
        let start = check % n;
        for i in 0..n {
            let v = min_max_difference(nums[((start + i) % n) as usize]);
            check = (check * 31 + v + pass) % 1000000007;
        }
    }
    println!("10 passes over 300000 numbers: checksum {check}");
}
