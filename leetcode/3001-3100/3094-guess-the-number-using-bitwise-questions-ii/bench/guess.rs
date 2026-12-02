// LeetCode #3094 bench -- the ★ arm's mirror: the zeros counted with 0,
// each bit asked once and again to flip n back.

struct Api {
    n: i64,
}

impl Api {
    fn common_bits(&mut self, num: i64) -> i64 {
        let same = (0..30).filter(|i| (self.n >> i) & 1 == (num >> i) & 1).count() as i64;
        self.n ^= num;
        same
    }
}

fn find_number(api: &mut Api) -> i64 {
    let zeros = api.common_bits(0);
    let mut n = 0;
    for i in 0..30 {
        if api.common_bits(1 << i) > zeros {
            n |= 1 << i;
        }
        api.common_bits(1 << i);
    }
    n
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 30000;
    let mut seed: i64 = 3094;
    let hidden: Vec<i64> = (0..count)
        .map(|_| {
            let hi = next_random(&mut seed);
            (hi << 15 | next_random(&mut seed)) % (1 << 30)
        })
        .collect();
    let mut check: i64 = 0;
    for &n in hidden.iter() {
        let mut api = Api { n };
        check = (check * 31 + find_number(&mut api)) % 1000000007;
    }
    println!("{} hidden numbers: checksum {}", count, check);
}
