// LeetCode #3093 bench -- the ★ arm's mirror: a trie of the container
// words read back to front, each node holding its best word.

fn string_indices(words_container: &[String], words_query: &[String]) -> Vec<i64> {
    let mut children: Vec<[i64; 26]> = vec![[-1; 26]];
    let mut best: Vec<usize> = vec![0];
    let lengths: Vec<usize> = words_container.iter().map(|w| w.len()).collect();
    for (index, word) in words_container.iter().enumerate() {
        let mut node = 0usize;
        if lengths[index] < lengths[best[0]] {
            best[0] = index;
        }
        for &b in word.as_bytes().iter().rev() {
            let c = (b - b'a') as usize;
            if children[node][c] < 0 {
                children[node][c] = children.len() as i64;
                children.push([-1; 26]);
                best.push(index);
            }
            node = children[node][c] as usize;
            if lengths[index] < lengths[best[node]] {
                best[node] = index;
            }
        }
    }
    let mut ans: Vec<i64> = Vec::new();
    for query in words_query.iter() {
        let mut node = 0usize;
        for &b in query.as_bytes().iter().rev() {
            let next = children[node][(b - b'a') as usize];
            if next < 0 {
                break;
            }
            node = next as usize;
        }
        ans.push(best[node] as i64);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn words(seed: &mut i64, count: i64, longest: i64, size: i64) -> Vec<String> {
    let letters: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut out = Vec::new();
    for _ in 0..count {
        let n = 1 + next_random(seed) % longest;
        out.push((0..n).map(|_| letters[(next_random(seed) % size) as usize]).collect());
    }
    out
}

fn main() {
    let (count, longest, size) = (150000i64, 30i64, 4i64);
    let mut seed: i64 = 3093;
    let container = words(&mut seed, count, longest, size);
    let queries = words(&mut seed, count, longest, size);
    let mut check: i64 = 0;
    for a in string_indices(&container, &queries) {
        check = (check * 31 + a) % 1000000007;
    }
    println!("{} words and {} queries of 1 to {} letters: checksum {}", count, count, longest, check);
}
