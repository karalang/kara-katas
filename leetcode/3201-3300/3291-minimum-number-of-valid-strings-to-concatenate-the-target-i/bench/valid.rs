// LeetCode #3291 -- the bench, in Rust, the same as valid.kara: the words
// in a trie, walked along the target from every position the fewest
// pieces reach; every node the walk passes ends a piece.

fn min_valid_strings(words: &Vec<String>, target: &String) -> i64 {
    let mut children: Vec<i64> = vec![-1; 26];
    for word in words.iter() {
        let mut node = 0usize;
        for &c in word.as_bytes().iter() {
            let letter = (c - b'a') as usize;
            if children[node * 26 + letter] < 0 {
                children[node * 26 + letter] = (children.len() / 26) as i64;
                children.extend(std::iter::repeat(-1).take(26));
            }
            node = children[node * 26 + letter] as usize;
        }
    }
    let text = target.as_bytes();
    let n = text.len();
    let none = n as i64 + 1;
    let mut fewest = vec![none; n + 1];
    fewest[0] = 0;
    for i in 0..n {
        if fewest[i] == none {
            continue;
        }
        let mut node: i64 = 0;
        let mut j = i;
        while j < n {
            node = children[node as usize * 26 + (text[j] - b'a') as usize];
            if node < 0 {
                break;
            }
            fewest[j + 1] = fewest[j + 1].min(fewest[i] + 1);
            j += 1;
        }
    }
    if fewest[n] == none { -1 } else { fewest[n] }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn text_of(length: i64, letters: i64, seed: &mut i64) -> String {
    let mut text = String::new();
    for _ in 0..length {
        text.push((97 + next_random(seed) % letters) as u8 as char);
    }
    text
}

fn main() {
    // 35 cases of 20 words of 1000 letters, 19 a run of 500 to 999 a's
    // and then a's and b's at random and one a b and then the same, and a
    // target of 5000, the constraints' most, of runs of up to 399 a's each
    // ended by a b, so that the walks run long, all drawn before any is
    // answered
    let mut seed = 3291i64;
    let mut cases: Vec<(Vec<String>, String)> = Vec::new();
    for _ in 0..35 {
        let mut words: Vec<String> = Vec::new();
        for _ in 0..19 {
            let run = 500 + next_random(&mut seed) % 500;
            let tail = text_of(1000 - run, 2, &mut seed);
            words.push(format!("{}{}", "a".repeat(run as usize), tail));
        }
        let tail = text_of(999, 2, &mut seed);
        words.push(format!("b{}", tail));
        let mut target = String::new();
        while target.len() < 5000 {
            let run = next_random(&mut seed) % 400;
            target.push_str(&"a".repeat(run as usize));
            target.push('b');
        }
        target.truncate(5000);
        cases.push((words, target));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (words, target) in cases.iter() {
        let pieces = min_valid_strings(words, target);
        total += pieces;
        check = (check * 31 + pieces + 1) % 1000000007;
    }
    println!("35 cases of 20 words and 5000 letters: piece sum {}, checksum {}", total, check);
}
