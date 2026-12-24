// LeetCode #2330 bench -- Go: the star arm (two pointers over
// the bytes, counting mismatched mirror pairs, stopping at the
// third) on 100000 random cases from the LCG: length 1..48 over
// `abcd`.
package main

import "fmt"

func makePalindrome(s string) bool {
	bad := 0
	i, j := 0, len(s)-1
	for i < j {
		if s[i] != s[j] {
			bad++
			if bad > 2 {
				return false
			}
		}
		i++
		j--
	}
	return true
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	letters := "abcd"
	var seed int64 = 2330
	var check int64
	for c := 0; c < 100000; c++ {
		n := 1 + nextRandom(&seed)%48
		buf := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			buf = append(buf, letters[nextRandom(&seed)%4])
		}
		var got int64
		if makePalindrome(string(buf)) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100000 random cases: checksum %d\n", check)
}
