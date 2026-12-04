// LeetCode #1864: Minimum Number of Swaps to Make the Binary String
// Alternating -- the bench in Rust: the same ★ algorithm and workload as
// min_swaps.kara.

fn swaps_to(s: &str, first: char) -> i64 {
    let mut misplaced_ones = 0;
    for (i, c) in s.chars().enumerate() {
        let want = if i % 2 == 0 { first } else if first == '0' { '1' } else { '0' };
        if c == '1' && want == '0' {
            misplaced_ones += 1;
        }
    }
    misplaced_ones
}

fn min_swaps(s: &str) -> i64 {
    let ones = s.chars().filter(|&c| c == '1').count() as i64;
    let zeros = s.len() as i64 - ones;
    if (ones - zeros).abs() > 1 {
        return -1;
    }
    if ones > zeros {
        swaps_to(s, '1')
    } else if zeros > ones {
        swaps_to(s, '0')
    } else {
        swaps_to(s, '0').min(swaps_to(s, '1'))
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1864;
    let mut strings: Vec<String> = Vec::new();
    for k in 0..100 {
        let mut chars: Vec<char> = vec!['1'; 500];
        chars.extend(std::iter::repeat('0').take(500 - k % 2));
        for i in (1..chars.len()).rev() {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            chars.swap(i, j);
        }
        strings.push(chars.iter().collect());
    }
    let mut check: i64 = 0;
    for call in 0..100000i64 {
        let k = ((check * 7 + call) % 100) as usize;
        check = (check * 31 + min_swaps(&strings[k]) + 1) % 1000000007;
    }
    println!("100000 calls: checksum {}", check);
}
