// LeetCode #3557 bench -- Go: the star
// arm (greedy by earliest finish, first
// occurrence since the last cut, reset
// on taking a substring) on 3000
// lowercase strings of length 2000
// generated in the loop from the LCG
// (seed 3557), each letter uniform in
// a..z. Generation is inside the timed
// region: 6000000 letters per run. The
// checksum folds in every answer as
// check = (check * 131 + got %
// 1000000007 + 1) % 1000000007.

package main

import "fmt"

func maxSubstrings(word string) int64 {
	var first [26]int64
	for c := range first {
		first[c] = -1
	}
	var count int64
	for i := 0; i < len(word); i++ {
		c := word[i] - 'a'
		if first[c] != -1 &&
			first[c] <= int64(i)-3 {
			count++
			for k := range first {
				first[k] = -1
			}
		} else if first[c] == -1 {
			first[c] = int64(i)
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3557
	var check int64
	for c := 0; c < 3000; c++ {
		bytes := make([]byte, 0, 2000)
		for i := 0; i < 2000; i++ {
			d := nextRandom(&seed) % 26
			bytes = append(bytes, byte('a'+d))
		}
		got := maxSubstrings(string(bytes))
		check = (check*131 + got%1000000007 + 1) %
			1000000007
	}
	fmt.Printf("3000 cases: checksum %d\n", check)
}
