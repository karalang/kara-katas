// LeetCode #1876: Substrings of Size Three with Distinct Characters -- the
// bench in Go: the same ★ algorithm and workload as count_good_substrings.kara.
package main

import "fmt"

var seed int64 = 1876

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func countGoodSubstrings(s string) int64 {
	c := []rune(s)
	var good int64
	for i := 0; i+2 < len(c); i++ {
		if c[i] != c[i+1] && c[i+1] != c[i+2] && c[i] != c[i+2] {
			good++
		}
	}
	return good
}

func main() {
	strings := make([]string, 0, 1000)
	for k := 0; k < 1000; k++ {
		letters := 2 + nextRandom()%25
		b := make([]byte, 100)
		for i := range b {
			b[i] = byte('a' + nextRandom()%letters)
		}
		strings = append(strings, string(b))
	}
	var check int64
	for call := int64(0); call < 1000000; call++ {
		good := countGoodSubstrings(strings[(check*7+call)%1000])
		check = (check*31 + good + 1) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
