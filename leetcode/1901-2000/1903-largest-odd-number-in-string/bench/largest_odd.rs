// LeetCode #1903 bench -- Rust: the star arm (five `rfind` probes
// and a slice) on 50 rounds of 100000 mostly-even digits with the
// only odd digit at index 9, so every probe scans nearly the whole
// string and the sliced answer is short.
fn largest_odd(num: &str) -> &str {
    let at = ['1', '3', '5', '7', '9']
        .iter()
        .filter_map(|d| num.rfind(*d))
        .max();
    match at {
        Some(i) => &num[..i + 1],
        None => "",
    }
}

fn main() {
    let mut seed: i64 = 1903;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let mut num = String::with_capacity(100000);
        for i in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let r = seed / 65536;
            let d = if i == 9 {
                7
            } else if i == 0 {
                2 + (r % 4) * 2
            } else {
                (r % 5) * 2
            };
            num.push((b'0' + d as u8) as char);
        }
        let got = largest_odd(&num);
        let digit_sum: i64 = got.bytes().map(|b| (b - b'0') as i64).sum();
        check = (check * 131 + got.len() as i64 * 1000 + digit_sum) % 1000000007;
    }
    println!("50 rounds of 100000 digits: checksum {}", check);
}
