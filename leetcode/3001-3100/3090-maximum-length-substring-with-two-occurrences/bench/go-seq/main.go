// LeetCode #3090 bench -- the ★ arm's mirror: a sliding window with
// counts in `[26]int64`, shrunk while the new letter has three copies.
package main

import "fmt"

func maximumLengthSubstring(s []byte) int64 {
	var counts [26]int64
	left := 0
	var best int64
	for right := range s {
		c := s[right] - 'a'
		counts[c]++
		for counts[c] > 2 {
			counts[s[left]-'a']--
			left++
		}
		best = max(best, int64(right-left+1))
	}
	return best
}

var seed int64 = 3090

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 12, 1000000
	letters := []byte("abcdefghijklmnopqrstuvwxyz")
	cases := make([][]byte, count)
	for i := range cases {
		// the alphabet's size grows with the string: 4 letters up to 26
		sizeOf := int64(4 + 2*i)
		s := make([]byte, size)
		for j := range s {
			s[j] = letters[nextRandom()%sizeOf]
		}
		cases[i] = s
	}
	var check int64
	for _, s := range cases {
		check = (check*31 + maximumLengthSubstring(s)) % 1000000007
	}
	fmt.Printf("%d strings of %d letters: checksum %d\n", count, size, check)
}
