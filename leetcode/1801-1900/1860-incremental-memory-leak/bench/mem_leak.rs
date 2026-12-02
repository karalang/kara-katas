// LeetCode #1860: Incremental Memory Leak -- the bench in Rust: the ★ arm
// over 6000 calls on 1000 pairs of sticks of up to 2^31 - 1 bits, built
// once, each call's pair drawn from the checksum so far.

fn mem_leak(memory1: i64, memory2: i64) -> Vec<i64> {
    let (mut first, mut second) = (memory1, memory2);
    let mut i = 1;
    loop {
        if first >= second {
            if first < i {
                break;
            }
            first -= i;
        } else {
            if second < i {
                break;
            }
            second -= i;
        }
        i += 1;
    }
    vec![i, first, second]
}

static mut SEED: i64 = 1860;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn wide_random() -> i64 {
    let high = next_random();
    high * 32768 + next_random()
}

fn main() {
    let mut pairs: Vec<(i64, i64)> = Vec::new();
    for _ in 0..1000 {
        let a = wide_random() % 2147483648;
        let b = wide_random() % 2147483648;
        pairs.push((a, b));
    }
    let mut check: i64 = 0;
    for call in 0..6000i64 {
        let (a, b) = pairs[((check * 7 + call) % 1000) as usize];
        for x in mem_leak(a, b) {
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("6000 calls: checksum {}", check);
}
