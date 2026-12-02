// LeetCode #3037: Find Pattern in Infinite Stream II -- the bench twin of
// stream.kara: KMP on the bits as they come, the failure table built
// first and each bit read once.
struct InfiniteStream {
    bits: Vec<i64>,
    at: usize,
}

impl InfiniteStream {
    fn next(&mut self) -> i64 {
        let bit = self.bits[self.at % self.bits.len()];
        self.at += 1;
        bit
    }
}

fn find_pattern(stream: &mut InfiniteStream, pattern: &[i64]) -> i64 {
    let m = pattern.len();
    let mut fail = vec![0usize; m];
    let mut k = 0;
    for i in 1..m {
        while k > 0 && pattern[i] != pattern[k] {
            k = fail[k - 1];
        }
        if pattern[i] == pattern[k] {
            k += 1;
        }
        fail[i] = k;
    }
    let mut matched = 0;
    let mut read = 0i64;
    loop {
        let bit = stream.next();
        read += 1;
        while matched > 0 && bit != pattern[matched] {
            matched = fail[matched - 1];
        }
        if bit == pattern[matched] {
            matched += 1;
        }
        if matched == m {
            return read - m as i64;
        }
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (200usize, 15i64);
    let mut seed = 3037;
    let mut streams: Vec<InfiniteStream> = Vec::new();
    let mut patterns: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let n = 20000 + next_random(&mut seed) % 20000;
        let bits: Vec<i64> = (0..n).map(|_| if next_random(&mut seed) % 8 < 7 { 1 } else { 0 }).collect();
        let len = 1000 + next_random(&mut seed) % 9001;
        let from = next_random(&mut seed) % n;
        patterns.push((0..len).map(|i| bits[((from + i) % n) as usize]).collect());
        streams.push(InfiniteStream { bits, at: 0 });
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for i in 0..count {
            streams[i].at = 0;
            check = (check * 31 + find_pattern(&mut streams[i], &patterns[i]) + round) % 1000000007;
        }
    }
    println!("{} streams of 20000 to 39999 bits, {} rounds: checksum {}", count, rounds, check);
}
