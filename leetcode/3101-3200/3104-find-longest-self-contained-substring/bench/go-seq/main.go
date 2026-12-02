// LeetCode #3104 bench -- the ★ arm's mirror: from each letter's first
// occurrence the substring grows right, its end pushed out to the last
// occurrence of each letter it takes in, dying on a letter seen before
// the start.
package main

import "fmt"

func maxSubstringLength(s []byte) int64 {
	n := int64(len(s))
	var first, last [26]int64
	for c := range first {
		first[c], last[c] = -1, -1
	}
	for i, b := range s {
		c := b - 'a'
		if first[c] < 0 {
			first[c] = int64(i)
		}
		last[c] = int64(i)
	}
	best := int64(-1)
	for c := 0; c < 26; c++ {
		start := first[c]
		if start < 0 {
			continue
		}
		end := last[c]
		for i := start; i < n; i++ {
			letter := s[i] - 'a'
			if first[letter] < start {
				break
			}
			end = max(end, last[letter])
			if i == end && end-start+1 < n {
				best = max(best, end-start+1)
			}
		}
	}
	return best
}

var seed int64 = 3104

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 24, 240000
	cases := make([][]byte, 0, count)
	for r := 0; r < count; r++ {
		// 12 blocks, block b of the letters 2b and 2b + 1, and string r
		// with a letter of block r % 12 written once more at the end
		s := make([]byte, 0, size+1)
		for b := 0; b < 12; b++ {
			for j := 0; j < size/12; j++ {
				s = append(s, byte('a'+2*int64(b)+nextRandom()%2))
			}
		}
		s = append(s, byte('a'+2*(r%12)))
		cases = append(cases, s)
	}
	check := int64(0)
	for _, s := range cases {
		check = (check*31 + maxSubstringLength(s) + 1) % 1000000007
	}
	fmt.Printf("%d strings of %d letters: checksum %d\n", count, size+1, check)
}
