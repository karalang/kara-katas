// LeetCode #3412 bench -- Go: the star arm (one stack
// of unmatched indices per letter; the closest
// unmatched mirror is the top of the mirror letter's
// stack) on 100 queries from the LCG, each of length
// 100000 (the constraint maximum) over the full
// alphabet. The checksum folds in each answer.
package main

import "fmt"

func findMirrorScore(s []byte) int64 {
	stacks := make([][]int64, 26)
	var score int64
	for i, ch := range s {
		c := int64(ch - 'a')
		if n := len(stacks[25-c]); n > 0 {
			score += int64(i) - stacks[25-c][n-1]
			stacks[25-c] = stacks[25-c][:n-1]
		} else {
			stacks[c] = append(stacks[c], int64(i))
		}
	}
	return score
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3412
	var check int64
	for q := 0; q < 100; q++ {
		s := make([]byte, 100000)
		for i := range s {
			s[i] = byte('a' + nextRandom(&seed)%26)
		}
		check = (check*131 + findMirrorScore(s)) % 1000000007
	}
	fmt.Printf("100 queries: checksum %d\n", check)
}
