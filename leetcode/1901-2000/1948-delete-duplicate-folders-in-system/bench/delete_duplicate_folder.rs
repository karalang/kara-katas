// LeetCode #1948 bench: ten random trees of 5000 folders named from three
// letters drawn once as path lists, then 100 calls of the ★ arm, each on
// the list the checksum so far picks; the folders left and their names
// counted into the checksum.
use std::collections::{BTreeMap, HashMap};

struct Folder {
    children: BTreeMap<String, usize>,
}

fn delete_duplicate_folder(paths: &[Vec<String>]) -> Vec<Vec<String>> {
    // the folders as a trie held in one Vec, index 0 the root, each
    // folder's subfolders kept by name in a BTreeMap
    let mut folders: Vec<Folder> = vec![Folder { children: BTreeMap::new() }];
    for path in paths {
        let mut at = 0;
        for name in path {
            at = match folders[at].children.get(name) {
                Some(&next) => next,
                None => {
                    folders.push(Folder { children: BTreeMap::new() });
                    let next = folders.len() - 1;
                    folders[at].children.insert(name.clone(), next);
                    next
                }
            };
        }
    }
    // each folder's signature, bottom up, as a subfolder comes after its parent
    let n = folders.len();
    let mut sig: Vec<String> = vec![String::new(); n];
    for u in (0..n).rev() {
        let mut s = String::new();
        for (name, &v) in folders[u].children.iter() {
            s.push_str(&format!("{}({})", name, sig[v]));
        }
        sig[u] = s;
    }
    let mut seen: HashMap<String, i64> = HashMap::new();
    for u in 1..n {
        if !sig[u].is_empty() {
            *seen.entry(sig[u].clone()).or_insert(0) += 1;
        }
    }
    let mut out: Vec<Vec<String>> = Vec::new();
    let mut stack: Vec<(usize, Vec<String>)> = vec![(0, Vec::new())];
    while let Some((u, path)) = stack.pop() {
        for (name, &v) in folders[u].children.iter() {
            if sig[v].is_empty() || seen.get(&sig[v]).copied().unwrap_or(0) < 2 {
                let mut longer = path.clone();
                longer.push(name.clone());
                out.push(longer.clone());
                stack.push((v, longer));
            }
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_paths(seed: &mut i64, size: usize, letters: i64) -> Vec<Vec<String>> {
    let mut paths: Vec<Vec<String>> = vec![Vec::new()];
    let mut taken: Vec<i64> = vec![0];
    while paths.len() < size + 1 {
        let parent = (next_random(seed) % paths.len() as i64) as usize;
        let start = next_random(seed) % letters;
        for k in 0..letters {
            let letter = (start + k) % letters;
            if taken[parent] & (1 << letter) == 0 {
                taken[parent] |= 1 << letter;
                let mut path = paths[parent].clone();
                path.push(((b'a' + letter as u8) as char).to_string());
                paths.push(path);
                taken.push(0);
                break;
            }
        }
    }
    paths.remove(0);
    paths
}

fn main() {
    let mut seed = 1948;
    let sets: Vec<Vec<Vec<String>>> = (0..10).map(|_| random_paths(&mut seed, 5000, 3)).collect();
    let mut check: i64 = 0;
    for _ in 0..100 {
        let left = delete_duplicate_folder(&sets[(check % 10) as usize]);
        let names: usize = left.iter().map(|p| p.len()).sum();
        check = (check * 31 + left.len() as i64 * 7 + names as i64) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
