// LeetCode #3039: Apply Operations to Make String Empty -- the bench
// twin of empty.kara: the counts found in one pass, then a second pass
// keeps each letter of the largest count at its last place, in order.
fn last_non_empty_string(s: &String) -> String {
    let bytes = s.as_bytes();
    let mut count = [0i64; 26];
    let mut last = [0usize; 26];
    for (i, &b) in bytes.iter().enumerate() {
        count[(b - b'a') as usize] += 1;
        last[(b - b'a') as usize] = i;
    }
    let most = *count.iter().max().unwrap();
    let mut answer = String::new();
    for (i, &b) in bytes.iter().enumerate() {
        let k = (b - b'a') as usize;
        if count[k] == most && last[k] == i {
            answer.push(b as char);
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (10, 500000, 12i64);
    let alphabet = b"abcdefghijklmnopqrstuvwxyz";
    let mut seed = 3039;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let mut s = String::new();
        for _ in 0..size {
            let k = (next_random(&mut seed) % 26) as usize;
            s.push(alphabet[k] as char);
        }
        cases.push(s);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for s in cases.iter() {
            let answer = last_non_empty_string(s);
            for b in answer.bytes() {
                check = (check * 31 + b as i64) % 1000000007;
            }
            check = (check * 31 + answer.len() as i64 + round) % 1000000007;
        }
    }
    println!("{} strings of {} letters, {} rounds: checksum {}", count, size, rounds, check);
}
