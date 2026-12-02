// LeetCode #3144 -- the ★ arm in Go: the fewest pieces for each prefix,
// the last piece grown leftwards with its counts, largest count and
// distinct letters kept; it is balanced exactly when the largest count
// times the distinct letters is its length.
package main

import "fmt"

func minimumSubstringsInPartition(s []byte) int64 {
	n := len(s)
	fewest := make([]int64, n+1)
	for i := range fewest {
		fewest[i] = int64(n)
	}
	fewest[0] = 0
	for end := 1; end <= n; end++ {
		var counts [26]int64
		largest := int64(0)
		distinct := int64(0)
		start := end
		for start > 0 {
			start--
			letter := s[start] - 'a'
			if counts[letter] == 0 {
				distinct++
			}
			counts[letter]++
			largest = max(largest, counts[letter])
			if largest*distinct == int64(end-start) {
				fewest[end] = min(fewest[end], fewest[start]+1)
			}
		}
	}
	return fewest[n]
}

var seed int64 = 3144

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	texts := [][]byte{}
	for letters := int64(1); letters <= 10; letters++ {
		s := make([]byte, 1000)
		for i := range s {
			s[i] = byte('a' + nextRandom()%letters)
		}
		texts = append(texts, s)
	}
	check := int64(0)
	for r := 0; r < 5; r++ {
		for _, s := range texts {
			check = (check*31 + minimumSubstringsInPartition(s)) % 1000000007
		}
	}
	fmt.Printf("10 strings of 1000 letters, 5 rounds: checksum %d\n", check)
}
