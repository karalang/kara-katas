// LeetCode #1869: Longer Contiguous Segments of Ones than Zeros -- the bench
// in Rust: the same ★ algorithm and workload as check_zero_ones.kara.

fn check_zero_ones(s: &str) -> bool {
    let mut longest = [0i64, 0];
    let mut run = 0;
    let mut last = ' ';
    for c in s.chars() {
        run = if c == last { run + 1 } else { 1 };
        last = c;
        let digit = if c == '1' { 1 } else { 0 };
        longest[digit] = longest[digit].max(run);
    }
    longest[1] > longest[0]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1869;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..1000 {
        let lean = 1 + next_random(&mut seed) % 9;
        let s: String = (0..100).map(|_| if next_random(&mut seed) % 10 < lean { '1' } else { '0' }).collect();
        strings.push(s);
    }
    let mut check: i64 = 0;
    for call in 0..1000000i64 {
        let yes = check_zero_ones(&strings[((check * 7 + call) % 1000) as usize]);
        check = (check * 31 + if yes { 2 } else { 1 }) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
