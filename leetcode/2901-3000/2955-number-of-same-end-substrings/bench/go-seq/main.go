// LeetCode #2955: Number of Same-End Substrings -- Go mirror of
// same.kara (★): prefix counts of every letter, and c * (c + 1) / 2
// same-end substrings for a letter seen c times in the range.
package main

import "fmt"

func sameEndSubstringCount(s []byte, queries [][2]int64) []int64 {
	n := len(s)
	before := make([][26]int64, n+1)
	for p := 0; p < n; p++ {
		before[p+1] = before[p]
		before[p+1][s[p]-'a']++
	}
	answers := make([]int64, len(queries))
	for k, q := range queries {
		var count int64
		for c := 0; c < 26; c++ {
			seen := before[q[1]+1][c] - before[q[0]][c]
			count += seen * (seen + 1) / 2
		}
		answers[k] = count
	}
	return answers
}

var seed int64 = 2955

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds, n = 10, 2, 30000
	texts := make([][]byte, count)
	queries := make([][][2]int64, count)
	for c := 0; c < count; c++ {
		texts[c] = make([]byte, n)
		for p := range texts[c] {
			texts[c][p] = "abcdefghijklmnopqrstuvwxyz"[nextRandom()%26]
		}
		queries[c] = make([][2]int64, n)
		for k := range queries[c] {
			a := nextRandom() % n
			b := nextRandom() % n
			queries[c][k] = [2]int64{min(a, b), max(a, b)}
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			for _, x := range sameEndSubstringCount(texts[c], queries[c]) {
				check = (check*31 + x + round) % 1000000007
			}
		}
	}
	fmt.Printf("%d texts of %d letters and queries, %d rounds: checksum %d\n", count, n, rounds, check)
}
